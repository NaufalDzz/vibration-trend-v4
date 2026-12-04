import json,math,os
def q(a,p=.5):return sorted(a)[int(p*(len(a)-1))]
def f(timestamps,values):
 t,y=timestamps,[*map(math.log,values)]
 n,a=len(y),sorted(y)
 if n>6:
  e,i=max((a[i+1]-a[i],i) for i in range(n-6))
  d,h=a[(n+i)//2]-a[i//2],(a[i]+a[i+1])/2
  if e>.4 and d>1.4:
   w=[i for i in range(n) if y[i]>h]
   if len(w)-4<=w[-3]-w[2] or t[w[-3]]-t[w[2]]<14 or d>2.5:t,y=zip(*[(t[i],y[i]) for i in w])
 if len(t)>14:
  u=[y[2],*y,y[-3]]
  w=[(t[i],y[i]) for i in range(len(t)) if abs(y[i]-q(u[i:i+3]))<.6]
  if len(w)>14:t,y=zip(*w)
 if len(t)<15 or t[-1]-t[0]<14:return'insufficient_data',None
 a,b,k=t[0],t[-1],len(t)
 w=max(1,(b-a)/100)
 m=[i for i in range(k) if t[i]//w!=t[i-1]//w]+[k]
 c,v=zip(*[(q(t[i:j]),q(y[i:j])) for i,j in zip(m,m[1:])])
 l=len(c)
 o=sum(v)/l
 def n(i,h):
  while i<k-7 and y[i]<h:i+=1
  while i>6 and y[i-1]>=h:i-=1
  return(t[i-1]+t[i])/2
 z,g=(0,),[(0,)]*2
 for j in range(2,l-2):
  i=m[j]
  if 6<=i<=k-7 and a+10<=c[j]<=b-14:
   u=v[:j]
   d=q(u)
   for r in range(j+2,l-1):
    x,w=v[j:r],v[r:]
    h,p=q(x),q(w)
    if h-d>=max(.2,1.5*(q(u,.8)-q(u,.2))) and min(q(x,.2)-d,h-q(u+w,.9))>=.3*(h-d) and p<=(d+h)/2 and x[0]<max(x):z=max(z,(h-p,i,(d+h)/2))
   for p in 0,.35,.7,1.1,1.5:
    w=[(i-c[j])**p for i in c[j:]]
    e=sum(w)
    h=sum(i*r for i,r in zip(v[j:],w))-o*e
    g[p>0]=max(g[p>0],((100-p)*h*abs(h)/(sum(i*i for i in w)-e*e/l),j))
 if z[0]:return'spike_recovery',n(z[1],z[2])
 if max(g)[0]:
  p=g[1][0]>1.02*g[0][0]
  j=g[p][1]
  u,x=v[:j],v[j:]
  d,r=q(u),len(x)//3
  w=q(x[2*r:])
  if q(y[m[j]:-5],.8)>d+.2 and w-d>=max(.2,q(u,.8)-q(u,.2)) and q(x,.2)-q(u,.2)>=.1:
   if p and w>q(x[r:2*r]):return'sustained_rise',c[j]
   return'step_stable',n(m[j],(d+q(x))/2)
 for r in range(2,6):
  if b-t[-r]<7:
   u,x=y[:-r],y[-r:]
   if min(x)-q(u)>=max(.2,1.5*(q(u,.8)-q(u,.2))) and x[0]<=x[-1]:return'insufficient_data',None
 return'no_change',None
a,b=os.environ.get('MAKEFUN_INPUT_DIR','/input'),os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for p in os.listdir(a):
 if p.endswith('.in'):
  with open(b+'/'+p[:-2]+'out','w') as o:json.dump(dict(zip(('label','onset_time'),f(**json.load(open(a+'/'+p))))),o)