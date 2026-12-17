"""Offline six-axis URDF fixture. No robot connection. Run prepare, CTest, then check."""
import sys, json, hashlib, xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
from numpy.polynomial import Chebyshev as Poly
from numpy import cross
root=Path(sys.argv[2]);root.mkdir(parents=True,exist_ok=True)
file=Path(sys.argv[3])
xml=ET.parse(file)
def vec(x,k):return np.fromstring(x.get(k),sep=' ')
def rot(a,k=2):
    c,s=np.cos(a),np.sin(a);z=c*0
    return np.roll(np.stack([c,-s,z,s,c,z,z,z,z+1],-1).reshape(c.shape+(3,3)),(k-2,k-2),(-2,-1))
def origin(e):
    o=e.find('origin');a,b,c=vec(o,'rpy')
    return vec(o,'xyz'),rot(c)@rot(b,1)@rot(a,0)
links=[];limits=[];parent='base_link'
for j in xml.findall('joint'):
    if j.get('type')!='revolute':continue
    assert j.find('parent').get('link')==parent and np.allclose(vec(j.find('axis'),'xyz'),[0,0,1])
    parent=j.find('child').get('link')
    e=xml.find("link[@name='%s']/inertial"%parent);r,U=origin(e)
    I=np.array([[float(e.find('inertia').get('i'+''.join(sorted([a,b])))) for a in 'xyz'] for b in 'xyz'])
    links.append((*origin(j),r,float(e.find('mass').get('value')),U@I@U.T))
    limits.append([float(j.find('limit').get(k)) for k in ['lower','upper','velocity','effort']])
lo,hi,vel,tau=np.array(limits).T
assert len(links)==6
bounds=np.array([vel,np.full(6,4.),np.full(6,20.),tau])
def mv(R,v):return np.einsum('...ij,...j->...i',R,v)
def fk(q):
    R=np.eye(3);p=0;axes=[];points=[]
    for angle,(d,U,*_) in zip(q,links):
        p=p+R@d;R=R@U@rot(angle);axes.append(R[:,2]);points.append(p)
    J=np.vstack([cross(axes,p-points).T,np.array(axes).T])
    return p,R,J
def ID(q,v,a):
    # World-frame Newton-Euler, zero payload. Shift all moments to base origin.
    R=np.eye(3);p=np.zeros(3);w=alpha=np.zeros_like(q[:,:3]);acc=np.array([0.,0.,9.80665]);body=[]
    for i,(d,U,r,m,I) in enumerate(links):
        dr=mv(R,d);p=p+dr;acc=acc+cross(alpha,dr)+cross(w,cross(w,dr))
        R=R@U@rot(q[:,i]);axis=R[:,:,2];dw=axis*v[:,i,None]
        alpha=alpha+axis*a[:,i,None]+cross(w,dw);w=w+dw
        rc=mv(R,r);H=R@I@R.transpose(0,2,1)
        F=m*(acc+cross(alpha,rc)+cross(w,cross(w,rc)))
        B=mv(H,alpha)+cross(w,mv(H,w))+cross(p+rc,F)
        body.append((axis,p,F,B))
    F=B=np.zeros(3);t=[]
    for axis,p,f,b in reversed(body):
        F=F+f;B=B+b;t.append(np.sum(axis*(B-cross(p,F)),axis=1))
    return np.array(t[::-1]).T
q0=np.array([.2,-.65,1.1,.6,1.,-.3])
p0,R0,_=fk(q0)
def target(n,s):
    if n=='MoveL':return p0+s*np.array([.045,.018,.012])
    return p0+.045*np.array([np.sin(1.4*s),1-np.cos(1.4*s),0])
def path(n):
    s=np.linspace(0,1,65)
    if n in ['MoveJ','ZeroTangent','TightJ']:
        u=4*(s-.5)**3+.5 if n=='ZeroTangent' else s
        Q=q0+u[:,None]*np.array([.35,-.22,.18,.16,-.1,.12]);degree=3
    else:
        q=q0.copy();Q=[];degree=14
        for t in s:
            for _ in range(25):
                p,R,J=fk(q);e=np.r_[target(n,t)-p,.5*cross(R.T,R0.T).sum(0)]
                if np.linalg.norm(e)<1e-13:break
                q+=np.linalg.solve(J,e)
            else:raise ValueError('IK failed')
            Q.append(q.copy())
    polys=[Poly.fit(s,col,degree) for col in np.array(Q).T]
    def sample(u):return [np.stack([p.deriv(k)(u) for p in polys],-1) for k in range(4)]
    return sample
result={'model_sha256':hashlib.sha256(file.read_bytes()).hexdigest(),'numpy':np.__version__}
for name in ['MoveJ','MoveL','Curve','ZeroTangent','TightJ']:
    if name=='TightJ':bounds[2,0]=2.5
    sample=path(name)
    if sys.argv[1]=='prepare':
        q,d,b,c=sample(np.linspace(0,1,4097));z=q*0;g=ID(q,z,z)
        data=np.hstack([d,b,c,ID(q,z,d)-g,ID(q,d,b)-g,g])
        with (root/(name+'.dat')).open('w') as f:
            np.savetxt(f,bounds);np.savetxt(f,data)
        continue
    s,v,a,j=np.loadtxt(root/(name+'.samples')).T
    q,d,b,c=sample(s);assert np.all((q>=lo)&(q<=hi))
    v,a,j=[t[:,None] for t in (v,a,j)]
    dq=d*v;ddq=d*a+b*v**2;dddq=d*j+3*b*v*a+c*v**3
    y=np.stack([dq,ddq,dddq,ID(q,dq,ddq)],axis=1)
    margin=bounds-abs(y);assert margin.min()>=-1e-8
    info={'samples':len(s),'min_margin_rad_s_rad_s2_rad_s3_Nm':margin.min((0,2)).tolist(),
          'max_utilization':(abs(y)/bounds).max((0,2)).tolist(),
          'mid_tangent_norm':float(np.linalg.norm(sample(.5)[1]))}
    if name=='ZeroTangent':assert info['mid_tangent_norm']<1e-12
    if name in ['MoveL','Curve']:
        errs=[]
        for u,Q in zip(s,q):
            p,R,J=fk(Q);errs.append([np.linalg.norm(p-target(name,u)),np.linalg.norm(R-R0),np.linalg.cond(J)])
        err=np.max(errs,axis=0);assert max(err[:2])<1e-7
        info['max_position_m_rotation_Frobenius_mixed_J_cond']=err.tolist()
    if name=='TightJ':assert info['max_utilization'][2]>.8
    result[name]=info
if sys.argv[1]=='check':
    print(json.dumps(result,indent=2));(root/'model.json').write_text(json.dumps(result,indent=2))

