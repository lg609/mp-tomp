#include "velocity_profile_topp3.hpp"
#include <algorithm>
#include <cmath>
#include <stdexcept>
namespace ARAL::plan::topp3 {
namespace {
void finiteVector(const std::vector<double>& x,std::size_t n,bool positive=false) {
    if(x.size()!=n) throw std::invalid_argument("dimension mismatch");
    for(double v:x) if(!std::isfinite(v)||(positive&&v<=0)) throw std::invalid_argument("bad coefficient or limit");
}
void intersect(Interval& I,double A,double B,double lo,double hi) {
    if(!I.valid) return;
    // Test attainable range first: zero coefficient handled without division.
    if(!std::isfinite(A)||!std::isfinite(B)||!std::isfinite(lo)||!std::isfinite(hi)||lo>hi) {I.valid=false;return;}
    double p=A*I.lo+B,q=A*I.hi+B;
    if(std::max(p,q)<lo || std::min(p,q)>hi) {I.valid=false;return;}
    if(A==0) return;
    double l=(lo-B)/A,r=(hi-B)/A;
    if(A<0) std::swap(l,r);
    I.lo=std::max(I.lo,l); I.hi=std::min(I.hi,r); I.valid=I.lo<=I.hi;
}
}
Capability calStaticMVC(const JointPathPoint& p,const JointLimits& lim) {
    std::size_t n=p.rs.size(); if(n==0) throw std::invalid_argument("empty joint path");
    finiteVector(p.rs,n);finiteVector(p.rss,n);finiteVector(p.rsss,n);
    finiteVector(lim.velocity,n,true);finiteVector(lim.acceleration,n,true);finiteVector(lim.jerk,n,true);
    if(!lim.torque.empty()||!lim.torque_rate.empty()) { finiteVector(p.M,n);finiteVector(p.C,n);finiteVector(p.g,n); }
    if(!lim.torque.empty()) finiteVector(lim.torque,n,true);
    if(!lim.torque_rate.empty()) {finiteVector(lim.torque_rate,n,true);finiteVector(p.Ms,n);finiteVector(p.Cs,n);finiteVector(p.gs,n);}
    Capability c;
    for(std::size_t k=0;k<n;++k) {
        if(p.rs[k]!=0) c.mvc=std::min(c.mvc,lim.velocity[k]/std::abs(p.rs[k]));
        c.second.push_back({p.rs[k],p.rss[k],0,-lim.acceleration[k],lim.acceleration[k]});
        c.third.push_back({p.rs[k],3*p.rss[k],p.rsss[k],0,-lim.jerk[k],lim.jerk[k]});
        if(!lim.torque.empty()) c.second.push_back({p.M[k],p.C[k],p.g[k],-lim.torque[k],lim.torque[k]});
        if(!lim.torque_rate.empty()) c.third.push_back({p.M[k],p.Ms[k]+2*p.C[k],p.Cs[k],p.gs[k],-lim.torque_rate[k],lim.torque_rate[k]});
    }
    return c;
}
Interval CalAccelerationCapability(const Capability& c,double v,double A) {
    Interval I{-A,A,std::isfinite(v)&&v>=0&&v<=c.mvc&&std::isfinite(A)&&A>0};
    for(const auto&r:c.second) intersect(I,r.A,r.B*v*v+r.C,r.lo,r.hi);
    return I;
}
Interval CalJerkCapability(const Capability& c,double v,double a,double J) {
    Interval I{-J,J,std::isfinite(v)&&v>=0&&v<=c.mvc&&std::isfinite(a)&&std::isfinite(J)&&J>0};
    // j=v*w; use time jerk, including v=0 and A=0.
    for(const auto&r:c.third) intersect(I,r.A,v*(r.B*a+r.C*v*v+r.D),r.lo,r.hi);
    return I;
}
}
