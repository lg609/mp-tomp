#include "velocity_profile_topp3.hpp"
#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
using namespace ARAL::plan::topp3;
void need(bool ok){if(!ok)throw std::runtime_error("audit assertion");}
int main(int argc,char** argv){
 std::cout<<std::setprecision(14);
 Options o;o.intervals=16;o.acceleration_bins=14;o.max_sd=2;o.max_sdd=5;o.max_sddd=10;
 VelocityProfileTOPP3 p;
 auto show=[](const Result&r){std::cout<<statusName(r.status)<<" "<<r.message<<" T="<<r.duration<<" solve="<<r.seconds<<" states="<<r.states<<" tested="<<r.tested_edges<<" feasible="<<r.feasible_edges<<"\n";};
 if(argc==1){
  auto plain=[](double){return Capability{};};
  auto test=[&](Status s,CapabilityProvider c,PathState a={}){auto r=p.computeTimeStamps(0,1,a,{},c,o);show(r);need(r.status==s);if(!r)need(p.segments().empty());};
  // A smooth, narrow speed dip strictly between both sampling grids.
  double mid=.5+1./4096;
  auto dip=[&](double s){Capability c;c.mvc=2*(1-std::exp(-std::pow((s-mid)*50000,2)));return c;};
  test(Status::OK,dip);double t;PathPVA y;need(p.lookUpTable(mid,t)&&p.pva(t,y));
  std::cout<<"missed MVC s="<<mid<<" v="<<y.sd<<" cap="<<dip(mid).mvc<<"\n";need(y.sd>dip(mid).mvc);
  test(Status::INVALID_INPUT,plain,{0,1});
  test(Status::NO_GRID_PATH,[](double){Capability c;c.mvc=0;return c;});
  test(Status::VALIDATION_FAILED,[](double s){Capability c;if(std::abs(s-(.5+1./2048))<1e-12)c.mvc=0;return c;});
  o.max_edges=1;test(Status::RESOURCE_LIMIT,plain);o.max_edges=100000000;
  o.intervals=24;test(Status::OK,plain);
  bool endpoint=p.lookUpTable(1.,t);
  std::cout<<std::setprecision(17)<<"exact_endpoint_lookup="<<endpoint<<" stored_end="<<p.segments().back().s0+p.segments().back().h<<"\n";
  o.intervals=16;o.acceleration_bins=1;test(Status::NO_GRID_PATH,plain);
  auto z=CalAccelerationCapability({2,{{0,2,0,-1,1}},{}},1,5);
  need(!z.valid);need(!CalJerkCapability({2,{},{{0,0,2,0,-1,1}}},1,0,10).valid);
  std::cout<<"zero coefficient residual rejection OK\n";return 0;
 }
 std::string name=argv[1];std::ifstream f(name+".dat");need(bool(f));
 JointLimits lim;for(auto*v:{&lim.velocity,&lim.acceleration,&lim.jerk,&lim.torque}){v->resize(6);for(double&x:*v)need(bool(f>>x));}
 std::vector<std::vector<double>> b(4097,std::vector<double>(36));
 for(auto&row:b)for(double&v:row)need(bool(f>>v));
 auto provider=[&](double s){
  double u=std::clamp(s,0.,1.)*4096;int i=std::min(4095,int(u));double a=u-i;
  JointPathPoint q;int k=0;
  for(auto*v:{&q.rs,&q.rss,&q.rsss,&q.M,&q.C,&q.g})for(int j=0;j<6;++j,++k)v->push_back((1-a)*b[i][k]+a*b[i+1][k]);
  return calStaticMVC(q,lim);
 };
 for(int i=0;i<3;++i){auto r=p.computeTimeStamps(0,1,{}, {},provider,o);show(r);need(bool(r));}
 std::ofstream out(name+".samples");out<<std::setprecision(17);
 double jump=0,inv=0;PathPVA last{};
 for(const auto&e:p.segments()){
  auto a=e.evalS(0);jump=std::max({jump,std::abs(a.sd-last.sd),std::abs(a.sdd-last.sdd)});
  for(int i=0;i<=257;++i){auto y=e.evalS(e.h*i/257.);out<<y.s<<" "<<y.sd<<" "<<y.sdd<<" "<<y.sddd<<"\n";last=y;}
 }
 using Clock=std::chrono::steady_clock;std::vector<double> us;
 for(int i=0;i<=4000;++i){double t=p.duration()*(i/4000.);PathPVA y;auto start=Clock::now();need(p.pva(t,y));us.push_back(std::chrono::duration<double,std::micro>(Clock::now()-start).count());double tt;need(p.lookUpTable(y.s,tt));inv=std::max(inv,std::abs(tt-t));}
 std::sort(us.begin(),us.end());std::cout<<"jump="<<jump<<" inverse_s="<<inv<<" pva_us_p50_p99_max="<<us[2000]<<" "<<us[3960]<<" "<<us.back()<<"\n";
 need(jump<1e-8&&inv<1e-7&&out.good());
}
