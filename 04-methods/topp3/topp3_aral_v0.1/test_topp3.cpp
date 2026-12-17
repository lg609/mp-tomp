#include "velocity_profile_topp3.hpp"
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
using namespace ARAL::plan::topp3;
void require(bool b,const char* m){if(!b)throw std::runtime_error(m);}
void run(const char* name,CapabilityProvider provider,Options o,PathState b0={},PathState b1={},bool csv=false){
    VelocityProfileTOPP3 p; auto r=p.computeTimeStamps(0,1,b0,b1,provider,o);
    std::cout<<name<<": "<<statusName(r.status)<<" T="<<r.duration<<" solve_s="<<r.seconds<<" states="<<r.states<<" edges="<<r.tested_edges<<" "<<r.message<<std::endl;
    require(bool(r),"solver failed");PathPVA a,b;require(p.pva(0,a)&&p.pva(p.duration(),b),"boundary pva");require(std::abs(a.sd-b0.sd)<1e-8&&std::abs(a.sdd-b0.sdd)<1e-8&&std::abs(b.sd-b1.sd)<1e-8&&std::abs(b.sdd-b1.sdd)<1e-8&&std::abs(b.s-1)<1e-8,"boundary mismatch");
    double old=-1,vr=0,ar=0,jr=0,tr=0,tdr=0,err=0;
    std::ofstream f;if(csv){f.open("curved_profile.csv");f<<"t,s,sd,sdd,sddd\n"<<std::setprecision(15);}
    for(int k=0;k<=2000;++k){double t=p.duration()*k/2000;PathPVA x;require(p.pva(std::min(t,p.duration()),x),"pva failure");require(x.s>=old-1e-10,"nonmonotonic");old=x.s;double tt;require(p.lookUpTable(std::clamp(x.s,0.,1.),tt),"inverse failed");err=std::max(err,std::abs(tt-t));auto c=provider(x.s);require(x.sd<=c.mvc+1e-8,"mvc violation");std::size_t n=c.second.size();vr=std::max(vr,x.sd);for(std::size_t i=0;i<n;++i){auto z=c.second[i];double y=z.A*x.sdd+z.B*x.sd*x.sd+z.C;require(y>=z.lo-1e-8&&y<=z.hi+1e-8,"second violation");double ratio=std::abs(y)/z.hi;if(csv&&i%2==1)tr=std::max(tr,ratio);else ar=std::max(ar,ratio);}for(std::size_t i=0;i<c.third.size();++i){auto z=c.third[i];double y=z.A*x.sddd+x.sd*(z.B*x.sdd+z.C*x.sd*x.sd+z.D);require(y>=z.lo-1e-8&&y<=z.hi+1e-8,"third violation");double ratio=std::abs(y)/z.hi;if(csv&&i%2==1)tdr=std::max(tdr,ratio);else jr=std::max(jr,ratio);}if(csv)f<<t<<','<<x.s<<','<<x.sd<<','<<x.sdd<<','<<x.sddd<<'\n';}
    require(err<1e-7,"time-position inverse error");
    std::cout<<"  max_sd="<<vr<<" max_acc_ratio="<<ar<<" max_jerk_ratio="<<jr<<" max_torque_ratio="<<tr<<" max_torque_rate_ratio="<<tdr<<" inverse_error_s="<<err<<std::endl;
    if(std::string(name).find("analytic")==0){double ref=std::cbrt(32./10);std::cout<<"  analytic_T="<<ref<<" relative_gap="<<r.duration/ref-1<<std::endl;require(r.duration>=ref-1e-7&&r.duration/ref<1.5,"analytic gap excessive");}
    require(!p.pva(-.1,a)&&!p.pva(p.duration()+.1,a),"invalid time accepted");
    p.reset();require(p.step(.001,a)&&p.step(p.duration(),b)&&std::abs(b.s-1)<1e-8,"step failed");
}
int main(){try{
    std::cout<<std::setprecision(9);
    Options o;o.intervals=24;o.acceleration_bins=18;o.max_sd=2;o.max_sdd=5;o.max_sddd=10;o.timeout_seconds=30;o.max_states=5000000;
    auto line=[](double){JointPathPoint p;p.rs={1};p.rss={0};p.rsss={0};return calStaticMVC(p,{{2},{5},{10},{},{}});};
    run("analytic coarse",line,o);o.intervals=40;o.acceleration_bins=24;run("analytic refined",line,o);
    o.intervals=28;o.acceleration_bins=20;o.max_sd=1.5;o.max_sdd=4;o.max_sddd=18;
    auto curve=[](double s){double k=6.283185307179586;JointPathPoint p;p.rs={1,.15*k*std::cos(k*s)};p.rss={0,-.15*k*k*std::sin(k*s)};p.rsss={0,-.15*k*k*k*std::cos(k*s)};p.M={p.rs[0],.5*p.rs[1]};p.C={p.rss[0],.5*p.rss[1]};p.g={.2*std::sin(s),.1*std::sin(k*s)};p.Ms={p.rss[0],.5*p.rss[1]};p.Cs={p.rsss[0],.5*p.rsss[1]};p.gs={.2*std::cos(s),.1*k*std::cos(k*s)};return calStaticMVC(p,{{1.5,1.2},{4,4},{18,22},{4,3},{16,12}});};
    run("curved dynamics",curve,o,{}, {},true);
    run("moving boundaries",line,o,{.3,.2},{.4,-.1});
    VelocityProfileTOPP3 p;auto bad=p.computeTimeStamps(0,1,{}, {},[](double){Capability c;c.mvc=0;return c;},o);require(bad.status==Status::NO_GRID_PATH,"blocked path accepted");
    auto z=CalJerkCapability(Capability{2,{},{{0,0,0,3,-1,1}}},1,0,10);require(!z.valid,"zero coefficient violation accepted");
    Options small=o;small.intervals=12;small.acceleration_bins=10;
    auto missed=p.computeTimeStamps(0,1,{}, {},[&](double s){auto c=line(s);if(std::abs(s-(.5+1./(12*128)))<1e-10)c.mvc=0;return c;},small);
    require(missed.status==Status::VALIDATION_FAILED,"dense validation failed to catch hidden cap");
    small.timeout_seconds=1e-12;require(p.computeTimeStamps(0,1,{}, {},line,small).status==Status::TIMEOUT,"timeout ignored");
    o.max_states=1;auto limited=p.computeTimeStamps(0,1,{}, {},line,o);require(limited.status==Status::RESOURCE_LIMIT,"resource budget ignored");
    std::cout<<"All tests passed.\n";return 0;
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}}
