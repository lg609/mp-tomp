#include "velocity_profile_topp3.hpp"
#include <algorithm>
#include <chrono>
#include <cmath>
#include <stdexcept>
#include <cstdint>
namespace ARAL::plan::topp3 {
namespace {
constexpr double inf=std::numeric_limits<double>::infinity();
using Clock=std::chrono::steady_clock;
double xs(const Segment& e,double u) {return ((e.c3*u+e.c2)*u+2*e.a0)*u+e.x0;}
double as(const Segment& e,double u) {return e.a0+e.c2*u+1.5*e.c3*u*u;}
double gauss(const Segment& e,double l,double r) {
    constexpr double p[]={.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363};
    constexpr double w[]={.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763};
    double m=(l+r)*.5,d=(r-l)*.5,sum=0;
    for(int k=0;k<4;++k) sum+=w[k]*(1/std::sqrt(xs(e,m-d*p[k]))+1/std::sqrt(xs(e,m+d*p[k])));
    return d*sum;
}
double integrate(const Segment& e,double l,double r,double whole,int depth=0) {
    double m=(l+r)*.5, a=gauss(e,l,m),b=gauss(e,m,r),z=a+b;
    if(!std::isfinite(z)) return inf;
    if(std::abs(z-whole)<=1e-9*std::max(1e-4,z)) return z;
    if(depth>=14) return inf; // fail closed on quadrature error
    return integrate(e,l,m,a,depth+1)+integrate(e,m,r,b,depth+1);
}
Segment space(double s,double h,double x,double a,double x1,double a1,bool cubic) {
    Segment e; e.s0=s;e.h=h;e.x0=x;e.a0=a;
    if(cubic) {double d=x1-x-2*a*h;e.c2=(3*d-2*(a1-a)*h)/(h*h);e.c3=(2*(a1-a)*h-2*d)/(h*h*h);}
    else e.c2=(a1-a)/h;
    return e;
}
Segment rest(double s,double h,double x,bool end) {
    Segment e; e.kind=end?Segment::Kind::END_REST:Segment::Kind::START_REST;e.s0=s;e.h=h;e.j=2*x*std::sqrt(x)/(9*h*h);e.T=3*h/std::sqrt(x);return e;
}
bool validCap(const Capability& c) {
    if(std::isnan(c.mvc)||c.mvc<0) return false;
    for(const auto&r:c.second) if(!std::isfinite(r.A)||!std::isfinite(r.B)||!std::isfinite(r.C)||!std::isfinite(r.lo)||!std::isfinite(r.hi)||r.lo>r.hi) return false;
    for(const auto&r:c.third) if(!std::isfinite(r.A)||!std::isfinite(r.B)||!std::isfinite(r.C)||!std::isfinite(r.D)||!std::isfinite(r.lo)||!std::isfinite(r.hi)||r.lo>r.hi) return false;
    return true;
}
bool inside(double y,double lo,double hi,double margin) {
    if(lo<0 && hi>0) {lo*=1-margin;hi*=1-margin;}
    return std::isfinite(y)&&y>=lo-1e-10*std::max(1.,std::abs(lo))&&y<=hi+1e-10*std::max(1.,std::abs(hi));
}
bool check(const Capability& c,const PathPVA& p,const Options& o,double margin) {
    if(!inside(p.sd,0,std::min(c.mvc,o.max_sd),0)||!inside(p.sdd,-o.max_sdd,o.max_sdd,0)||!inside(p.sddd,-o.max_sddd,o.max_sddd,0)) return false;
    double x=p.sd*p.sd;
    for(const auto&r:c.second) if(!inside(r.A*p.sdd+r.B*x+r.C,r.lo,r.hi,margin)) return false;
    for(const auto&r:c.third) if(!inside(r.A*p.sddd+p.sd*(r.B*p.sdd+r.C*x+r.D),r.lo,r.hi,margin)) return false;
    return true;
}
// Exact polynomial extrema for phase x and a; conservative bound on |v*w|.
bool phaseFeasible(const Segment& e,const Options& o) {
    if(e.kind!=Segment::Kind::SPACE) {auto p=e.evalS(e.kind==Segment::Kind::START_REST?e.h:0);return p.sd<=o.max_sd*(1+1e-12)&&std::abs(p.sdd)<=o.max_sdd*(1+1e-12)&&e.j<=o.max_sddd*(1+1e-12);}
    double mn=std::min(xs(e,0),xs(e,e.h)),mx=std::max(xs(e,0),xs(e,e.h));
    auto add=[&](double u){if(u>0&&u<e.h){double z=xs(e,u);mn=std::min(mn,z);mx=std::max(mx,z);}};
    double A=1.5*e.c3,B=e.c2,C=e.a0;
    if(A==0) {if(B!=0) add(-C/B);} else {double d=B*B-4*A*C;if(d>=0){double q=-.5*(B+std::copysign(std::sqrt(d),B));if(q!=0){add(q/A);add(C/q);}else add(-B/(2*A));}}
    if(!(mn>0)||!std::isfinite(mx)||mx>o.max_sd*o.max_sd*(1+1e-12)) return false;
    double am=std::max(std::abs(e.a0),std::abs(as(e,e.h)));
    if(e.c3!=0){double u=-e.c2/(3*e.c3);if(u>0&&u<e.h) am=std::max(am,std::abs(as(e,u)));}
    double wm=std::max(std::abs(e.c2),std::abs(e.c2+3*e.c3*e.h));
    return am<=o.max_sdd*(1+1e-12)&&wm*std::sqrt(mx)<=o.max_sddd*(1+1e-12);
}
}
PathPVA Segment::evalS(double u) const {
    u=std::clamp(u,0.,h);
    if(kind!=Kind::SPACE) {double t=std::cbrt(6*(kind==Kind::START_REST?u:h-u)/j);return {s0+u,.5*j*t*t,(kind==Kind::START_REST?1:-1)*j*t,j};}
    double x=xs(*this,u), v=std::sqrt(x);return {s0+u,v,as(*this,u),v*(c2+3*c3*u)};
}
double Segment::timeAt(double u) const {
    u=std::clamp(u,0.,h);if(u==0)return 0;
    if(kind==Kind::START_REST)return std::cbrt(6*u/j);
    if(kind==Kind::END_REST){double r=std::cbrt(1-u/h);return T*(u/h)/(1+r+r*r);}
    return integrate(*this,0,u,gauss(*this,0,u));
}
double Segment::positionAt(double t) const {
    if(t<=0)return 0;
    if(t>=T)return h;
    if(kind==Kind::START_REST)return j*t*t*t/6;
    if(kind==Kind::END_REST){double z=t/T;return h*z*(3-3*z+z*z);}
    double l=0,r=h;for(int k=0;k<48;++k){double m=(l+r)*.5,z=timeAt(m);if(!std::isfinite(z))return std::numeric_limits<double>::quiet_NaN();if(z<t)l=m;else r=m;}return (l+r)*.5;
}
const char* statusName(Status s) {switch(s){case Status::OK:return "OK";case Status::INVALID_INPUT:return "INVALID_INPUT";case Status::NO_GRID_PATH:return "NO_GRID_PATH";case Status::RESOURCE_LIMIT:return "RESOURCE_LIMIT";case Status::TIMEOUT:return "TIMEOUT";case Status::VALIDATION_FAILED:return "VALIDATION_FAILED";}return "UNKNOWN";}
Result VelocityProfileTOPP3::computeTimeStamps(double s0,double s1,PathState start,PathState finish,const CapabilityProvider& provider,const Options& o) {
    segments_.clear();times_.clear();cursor_=0;Result result;auto begin=Clock::now();
    auto elapsed=[&]{return std::chrono::duration<double>(Clock::now()-begin).count();};
    auto done=[&](Status st,const std::string& msg){result.status=st;result.message=msg;result.seconds=elapsed();if(st!=Status::OK){segments_.clear();times_.clear();}else result.duration=duration();return result;};
    if(!provider||!std::isfinite(s0)||!std::isfinite(s1)||s1<=s0||o.intervals<3||o.intervals>10000||o.acceleration_bins<1||o.acceleration_bins>10000||o.edge_samples<2||o.edge_samples>10000||o.validation_samples<o.edge_samples||o.validation_samples>100000||!std::isfinite(o.max_sd)||o.max_sd<=0||!std::isfinite(o.max_sdd)||o.max_sdd<=0||!std::isfinite(o.max_sddd)||o.max_sddd<=0||!std::isfinite(o.timeout_seconds)||o.timeout_seconds<=0||!std::isfinite(o.margin)||o.margin<0||o.margin>=1) return done(Status::INVALID_INPUT,"bad path or options");
    for(auto b:{start,finish}) if(!std::isfinite(b.sd)||!std::isfinite(b.sdd)||b.sd<0||b.sd>o.max_sd||std::abs(b.sdd)>o.max_sdd||(b.sd==0&&b.sdd!=0))return done(Status::INVALID_INPUT,"zero velocity with nonzero acceleration unsupported, or invalid boundary");
    try {
        const int N=o.intervals,K=o.acceleration_bins,na=2*K+1;
        const double h=(s1-s0)/N,da=o.max_sdd/K,dx=h*da/2,ratio=o.max_sd*o.max_sd/dx;
        if(!(dx>0)||!std::isfinite(ratio)||ratio>10000000||ratio<1)return done(Status::RESOURCE_LIMIT,"phase lattice too large or too coarse");
        const int nx=static_cast<int>(std::floor(ratio+1e-10));
        const std::size_t stride=std::size_t(nx)*na;
        if(stride>std::size_t(std::numeric_limits<int>::max())||stride>o.max_states/std::size_t(N-1))return done(Status::RESOURCE_LIMIT,"DP state budget exceeded");
        result.states=stride*(N-1);
        auto index=[&](int ix,int k){return std::size_t(ix-1)*na+std::size_t(k+K);};
        auto spos=[&](int i){return s0+i*h;};
        std::vector<std::vector<Capability>> caps(N);
        for(int i=0;i<N;++i) for(int n=0;n<=o.edge_samples;++n){if(elapsed()>o.timeout_seconds)return done(Status::TIMEOUT,"precomputation timeout");auto c=provider(spos(i)+h*n/o.edge_samples);if(!validCap(c))return done(Status::INVALID_INPUT,"invalid capability sample");caps[i].push_back(std::move(c));}
        std::vector<std::vector<double>> V(N); // V_i finite iff node belongs to discretized controllable set K_i
        std::vector<std::vector<int>> next(N);
        for(int i=1;i<N;++i){V[i].assign(stride,inf);next[i].assign(stride,-1);}
        auto xmaxAt=[&](int i){double v=std::min(o.max_sd,caps[i].front().mvc);return std::min(nx,static_cast<int>(std::floor(v*v/dx+1e-10)));};
        auto stateOK=[&](int i,int ix,int k){auto& c=caps[i].front();double v=std::sqrt(ix*dx),a=k*da;auto A=CalAccelerationCapability(c,v,o.max_sdd);return A.valid&&inside(a,A.lo,A.hi,0);};
        bool budget=false,timeout=false;
        auto evaluate=[&](int i,Segment& e){
            if(++result.tested_edges>o.max_edges){budget=true;return false;}
            if((result.tested_edges%1024==0)&&elapsed()>o.timeout_seconds){timeout=true;return false;}
            if(!phaseFeasible(e,o))return false;
            for(int n=0;n<=o.edge_samples;++n)if(!check(caps[i][n],e.evalS(h*n/o.edge_samples),o,o.margin))return false;
            if(e.kind==Segment::Kind::SPACE)e.T=e.timeAt(h);
            if(!(e.T>0)||!std::isfinite(e.T))return false;
            ++result.feasible_edges;return true;
        };
        auto endEdge=[&](int ix,int k){return finish.sd==0?rest(spos(N-1),h,ix*dx,true):space(spos(N-1),h,ix*dx,k*da,finish.sd*finish.sd,finish.sdd,true);};
        // Backward terminal predecessor: enforce BOTH terminal speed and acceleration.
        for(int ix=1;ix<=xmaxAt(N-1);++ix)for(int k=-K;k<=K;++k){
            if(finish.sd==0 && (k>=0||ix!=-3*k))continue;
            if(!stateOK(N-1,ix,k))continue;
            auto e=endEdge(ix,k);if(evaluate(N-1,e))V[N-1][index(ix,k)]=e.T;
            if(budget||timeout)return done(budget?Status::RESOURCE_LIMIT:Status::TIMEOUT,"terminal search limit");
        }
        // Backward dynamic programming on exact constant-w transitions.
        for(int i=N-2;i>=1;--i){
            int lim=xmaxAt(i),lim1=xmaxAt(i+1);
            for(int ix=1;ix<=lim;++ix)for(int k=-K;k<=K;++k){
                if(!stateOK(i,ix,k))continue;
                auto idx=index(ix,k); double x=ix*dx,a=k*da;
                for(int k1=-K;k1<=K;++k1){
                    int ix1=ix+2*(k+k1);if(ix1<1||ix1>lim1)continue;
                    auto idx1=index(ix1,k1);if(!std::isfinite(V[i+1][idx1]))continue;
                    auto e=space(spos(i),h,x,a,ix1*dx,k1*da,false);
                    if(evaluate(i,e)&&e.T+V[i+1][idx1]<V[i][idx]){V[i][idx]=e.T+V[i+1][idx1];next[i][idx]=static_cast<int>(idx1);}
                    if(budget||timeout)return done(budget?Status::RESOURCE_LIMIT:Status::TIMEOUT,"backward search limit");
                }
            }
            if(elapsed()>o.timeout_seconds)return done(Status::TIMEOUT,"backward search timeout");
        }
        // Forward: choose initial edge minimizing total time, then follow stored policy.
        auto startEdge=[&](int ix,int k){return start.sd==0?rest(s0,h,ix*dx,false):space(s0,h,start.sd*start.sd,start.sdd,ix*dx,k*da,true);};
        double best=inf;int chosen=-1;Segment first;
        for(int ix=1;ix<=xmaxAt(1);++ix)for(int k=-K;k<=K;++k){
            if(start.sd==0&&(k<=0||ix!=3*k))continue;
            auto idx=index(ix,k);if(!std::isfinite(V[1][idx]))continue;
            auto e=startEdge(ix,k);if(evaluate(0,e)&&e.T+V[1][idx]<best){best=e.T+V[1][idx];chosen=static_cast<int>(idx);first=e;}
            if(budget||timeout)return done(budget?Status::RESOURCE_LIMIT:Status::TIMEOUT,"initial search limit");
        }
        if(chosen<0)return done(Status::NO_GRID_PATH,"no feasible path in this lattice (not proof of continuous infeasibility)");
        segments_.push_back(first);
        auto decode=[&](int id){return std::pair<int,int>{id/na+1,id%na-K};};
        for(int i=1;i<N-1;++i){auto [ix,k]=decode(chosen);int id=next[i][chosen];if(id<0)return done(Status::VALIDATION_FAILED,"broken policy");auto [ix1,k1]=decode(id);auto e=space(spos(i),h,ix*dx,k*da,ix1*dx,k1*da,false);e.T=e.timeAt(h);segments_.push_back(e);chosen=id;}
        auto [ix,k]=decode(chosen);auto end=endEdge(ix,k);if(end.kind==Segment::Kind::SPACE)end.T=end.timeAt(h);segments_.push_back(end);
        // Independent dense re-evaluation using provider, NOT the cached edge samples.
        times_.push_back(0);PathPVA previous{s0,start.sd,start.sdd,0};
        for(auto& e:segments_){
            auto left=e.evalS(0);if(std::abs(left.sd-previous.sd)>1e-8||std::abs(left.sdd-previous.sdd)>1e-8||std::abs(left.s-previous.s)>1e-8||!phaseFeasible(e,o)||!std::isfinite(e.T)||e.T<=0)return done(Status::VALIDATION_FAILED,"continuity or phase validation failed");
            for(int n=0;n<=o.validation_samples;++n){if(elapsed()>o.timeout_seconds)return done(Status::TIMEOUT,"validation timeout");auto p=e.evalS(h*n/o.validation_samples);auto c=provider(p.s);if(!validCap(c)||!check(c,p,o,0))return done(Status::VALIDATION_FAILED,"dense constraint check failed at s="+std::to_string(p.s));}
            previous=e.evalS(h);times_.push_back(times_.back()+e.T);
            if(!std::isfinite(times_.back())||times_.back()<=times_[times_.size()-2])return done(Status::VALIDATION_FAILED,"invalid time mapping");
        }
        if(std::abs(previous.sd-finish.sd)>1e-8||std::abs(previous.sdd-finish.sdd)>1e-8||std::abs(previous.s-s1)>1e-8)return done(Status::VALIDATION_FAILED,"terminal mismatch");
        return done(Status::OK,"sample-validated discrete optimum; not continuous-domain certificate");
    }catch(const std::bad_alloc&){return done(Status::RESOURCE_LIMIT,"allocation failed");}catch(const std::exception& e){return done(Status::INVALID_INPUT,e.what());}catch(...){return done(Status::INVALID_INPUT,"provider exception");}
}
bool VelocityProfileTOPP3::pva(double t,PathPVA& p) const {
    if(segments_.empty()||!std::isfinite(t)||t<0||t>duration())return false;
    auto it=std::upper_bound(times_.begin(),times_.end(),t);std::size_t i=std::min(segments_.size()-1,std::size_t(it-times_.begin()-1));auto& e=segments_[i];double u=t==times_[i+1]?e.h:e.positionAt(t-times_[i]);if(!std::isfinite(u))return false;p=e.evalS(u);return std::isfinite(p.sd)&&std::isfinite(p.sdd)&&std::isfinite(p.sddd);
}
bool VelocityProfileTOPP3::lookUpTable(double s,double& t) const {
    if(segments_.empty()||!std::isfinite(s)||s<segments_.front().s0||s>segments_.back().s0+segments_.back().h)return false;
    auto it=std::upper_bound(segments_.begin(),segments_.end(),s,[](double value,const Segment& e){return value<e.s0;});auto i=std::size_t(it-segments_.begin()-1);if(s==segments_[i].s0+segments_[i].h){t=times_[i+1];return true;}t=times_[i]+segments_[i].timeAt(s-segments_[i].s0);return std::isfinite(t);
}
bool VelocityProfileTOPP3::step(double dt,PathPVA& p) {
    if(segments_.empty()||!std::isfinite(dt)||dt<0)return false;
    double t=std::min(duration(),cursor_+dt);
    if(!pva(t,p))return false;
    cursor_=t;return true;
}

}
