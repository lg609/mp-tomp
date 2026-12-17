#pragma once
#include <cstddef>
#include <functional>
#include <limits>
#include <string>
#include <vector>

// Standalone research prototype; no ARAL private headers required.
namespace ARAL::plan::topp3 {
struct PathState { double sd=0, sdd=0; }; // actual velocity and acceleration
struct PathPVA { double s=0, sd=0, sdd=0, sddd=0; };
struct Interval { double lo=0, hi=0; bool valid=false; };
struct SecondOrderRow { double A=0,B=0,C=0,lo=0,hi=0; }; // lo <= A*a+B*x+C <= hi
struct ThirdOrderRow { double A=0,B=0,C=0,D=0,lo=0,hi=0; }; // lo <= v*(A*w+B*a+C*x+D) <= hi
struct Capability {
    double mvc=std::numeric_limits<double>::infinity();
    std::vector<SecondOrderRow> second;
    std::vector<ThirdOrderRow> third;
};
struct JointPathPoint {
    std::vector<double> rs,rss,rsss; // q', q'', q''' wrt SAME global phase s
    std::vector<double> M,C,g; // optional: tau=M*a+C*x+g (path coefficients, not full matrix)
    std::vector<double> Ms,Cs,gs; // optional: derivatives of these coefficients
};
struct JointLimits {
    std::vector<double> velocity,acceleration,jerk; // positive symmetric bounds
    std::vector<double> torque,torque_rate; // optional positive symmetric bounds
};
Capability calStaticMVC(const JointPathPoint&,const JointLimits&);
Interval CalAccelerationCapability(const Capability&, double sd, double phase_acc);
Interval CalJerkCapability(const Capability&,double sd,double sdd,double phase_jerk);
using CapabilityProvider=std::function<Capability(double)>;
struct Options {
    int intervals=40; // uniform global phase grid
    int acceleration_bins=16; // positive side of symmetric a grid
    double max_sd=2, max_sdd=4, max_sddd=20; // explicit phase bounds, not inferred from joint limits
    int edge_samples=5; // subdivisions, check endpoints too
    int validation_samples=128;
    std::size_t max_states=2000000; // total DP states
    std::size_t max_edges=100000000;
    double timeout_seconds=15; // cooperative, not hard RT deadline
    double margin=0.005; // shrink symmetric around zero only when interval contains zero
};
enum class Status { OK, INVALID_INPUT, NO_GRID_PATH, RESOURCE_LIMIT, TIMEOUT, VALIDATION_FAILED };
struct Result {
    Status status=Status::INVALID_INPUT;
    std::string message;
    std::size_t states=0, tested_edges=0, feasible_edges=0;
    double seconds=0, duration=0;
    explicit operator bool() const { return status==Status::OK; }
};
struct Segment {
    enum class Kind { SPACE, START_REST, END_REST };
    Kind kind=Kind::SPACE;
    double s0=0,h=0,x0=0,a0=0,c2=0,c3=0; // x(u)=x0+2*a0*u+c2*u^2+c3*u^3
    double j=0, T=0; // rest arcs use constant positive time jerk
    PathPVA evalS(double u) const;
    double timeAt(double u) const;
    double positionAt(double t) const;
};
class VelocityProfileTOPP3 {
public:
    Result computeTimeStamps(double s0,double s1,PathState start,PathState finish,
                             const CapabilityProvider&,const Options& = {});
    bool pva(double t, PathPVA&) const; // t in [0,T], jerk right-continuous except final left
    bool lookUpTable(double s,double& t) const;
    bool step(double dt,PathPVA&); // advances cursor, saturates at T
    void reset() { cursor_=0; }
    double duration() const { return times_.empty()?0:times_.back(); }
    const std::vector<Segment>& segments() const { return segments_; }
    const std::vector<double>& durations() const { return times_; }
private:
    std::vector<Segment> segments_;
    std::vector<double> times_;
    double cursor_=0;
};
const char* statusName(Status);
}
