"""解析假设算例，校对章节增量。无产品参数，不验证控制器或实机。"""
from fractions import Fraction as Q
from math import cos, sin, sqrt, exp, hypot, isclose


def interval(rows, low=None, high=None):
    """无量纲的有理数参照计算，None 端点表示无界，返回 None 表示空集。"""
    for lower, alpha, beta, upper in rows:
        if lower > upper:
            return None
        if alpha == 0:
            if not lower <= beta <= upper:
                return None
            continue
        a, b = sorted((Q(lower - beta) / alpha, Q(upper - beta) / alpha))
        low = max(low, a) if low is not None else a
        high = min(high, b) if high is not None else b
        if low is not None and high is not None and low > high:
            return None
    return low, high


def check_limits():
    assert interval([(-1, 0, 0, 1)]) == (None, None)
    assert interval([(-1, 0, 2, 1)]) is None
    assert interval([(-2, 2, 0, 4), (-1, -2, 1, 3)]) == (-1, 1)
    assert interval([(0, 1, 0, 1), (1, 1, 0, 2)]) == (1, 1)
    assert interval([(0, 1, 0, 1), (2, 1, 0, 3)]) is None
    eps = Q(1, 10**12)
    assert interval([(-1, eps, 1, 1)], -1, 1) == (-1, 0)
    assert interval([(-1, -eps, 1, 1)], -1, 1) == (0, 1)
    # M = [[2,1],[1,2]], h = 0, 力矩率盒 [-1,1]^2
    def feasible(x, y):
        return max(abs(2*x+y), abs(x+2*y)) <= 1
    assert feasible(1, -1) and feasible(-1, 1) and not feasible(1, 1)


def sample(t):
    # 单轴可变惯量，科氏项与惯量一致，黏性摩擦显含速度。
    s, v, a, j = .3+.5*t+.1*t*t-.05*t**3, .5+.2*t-.15*t*t, .2-.3*t, -.3
    q, p, r = s+s**3, 1+3*s*s, 6*s
    dq, ddq, jerk = p*v, r*v*v+p*a, 6*v**3+3*r*v*a+p*j
    m, mq = 2+q*q, 2*q
    tau = m*ddq+q*dq*dq+sin(q)+.2*dq
    direct = m*jerk+mq*dq*ddq+(dq*dq+cos(q))*dq+(2*q*dq+.2)*ddq
    A, As = m*p, mq*p*p+m*r
    B, Bs = m*r+q*p*p, mq*p*r+6*m+p**3+2*q*p*r
    path = A*j+(As+2*B)*v*a+Bs*v**3+cos(q)*p*v+.2*(r*v*v+p*a)
    return tau, direct, path


def check_derivative():
    err = []
    for t in (0, .2, .5, .8):
        _, direct, path = sample(t)
        assert isclose(direct, path, abs_tol=1e-12, rel_tol=1e-12)
        h = 1e-5
        diff = (sample(t+h)[0]-sample(t-h)[0])/(2*h)
        err.append(abs(direct-diff))
    assert max(err) < 1e-7
    print(f"max |direct - difference| = {max(err):.3g}")


def check_envelope():
    omega, zeta, pos, vel = 10., .05, .03, -.4
    wd = omega*sqrt(1-zeta**2)
    b = (vel+zeta*omega*pos)/wd
    assert isclose(wd*b-zeta*omega*pos, vel)
    for k in range(1001):
        t = k/1000
        decay = exp(-zeta*omega*t)
        response = decay*(pos*cos(wd*t)+b*sin(wd*t))
        assert abs(response) <= hypot(pos, b)*decay+1e-15


if __name__ == "__main__":
    check_limits()
    check_derivative()
    check_envelope()
    assert [t-m for t, m in zip([2110,1914,1842], [1680,1756,1740])] == [430,158,102]
    print("Analytic examples and Table V arithmetic passed.")
