# own interface sounds made from sine and noise
import numpy as np
SR=48000; _r=np.random.default_rng(3)
def T(d): return np.arange(int(d*SR))/SR
def lp(x,n): return np.convolve(x,np.ones(n)/n,'same')
def tick(p=1.): t=T(.03); return .10*np.sin(2*np.pi*2600*p*t)*np.exp(-t*210)+.07*lp(_r.standard_normal(len(t)),3)*np.exp(-t*320)
def click(): t=T(.09); a=.32*np.sin(2*np.pi*1500*t)*np.exp(-t*120)+.18*lp(_r.standard_normal(len(t)),4)*np.exp(-t*260); b=np.zeros_like(a); n=int(.045*SR); b[n:]=a[:-n]*.6; return a+b
def pop(p=1.): t=T(.14); return .30*np.sin(2*np.pi*p*(300*t+1500*t*t))*np.exp(-t*30)
def drop(p=1.): t=T(.22); return .22*np.sin(2*np.pi*p*(620*t+900*t*t))*np.exp(-t*20)+.08*np.sin(2*np.pi*p*1240*t)*np.exp(-t*30)
def whoosh(d=.45,a=.22,lo=26):
    n=int(d*SR); x=_r.standard_normal(n); u=np.linspace(0,1,n); y=lp(x,lo)*(1-u)+lp(x,6)*u*.55; return a*2.0*y*np.sin(np.pi*u)**2.2
def imp(a=.5): t=T(.55); return a*np.sin(2*np.pi*(46*t+22*(1-np.exp(-t*16))))*np.exp(-t*7)+a*.22*lp(_r.standard_normal(len(t)),10)*np.exp(-t*45)
def ding(p=1.): t=T(.8); return sum(a*np.sin(2*np.pi*f*p*t)*np.exp(-t*k) for f,a,k in((1318,.13,6),(1976,.09,8),(2637,.05,11)))
def err(): t=T(.32); s=np.sign(np.sin(2*np.pi*150*t))*.5+np.sin(2*np.pi*113*t); g=((t<.12)|(t>.17))*1.; return .15*lp(s*lp(g,200),14)
def shim(p=1.): t=T(1.1); return sum(.045*np.sin(2*np.pi*f*p*t+i)*np.clip((t-i*.05)*30,0,1)*np.exp(-np.maximum(0,t-i*.05)*5) for i,f in enumerate((1047,1319,1568,2093,2637)))
def swell(d=1.2,f=110): t=T(d); u=t/d; return .16*(np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.5*t)+.3*np.sin(2*np.pi*f*2.01*t))*np.sin(np.pi*u)**2
F=dict(tick=tick,click=click,pop=pop,drop=drop,whoosh=whoosh,imp=imp,ding=ding,err=err,shim=shim,swell=swell)
def mixdown(ev,tot):
    a=np.zeros(int(tot*SR)+SR*2)
    for e in ev:
        t,n,*x=e; g=1.
        if x and isinstance(x[-1],dict): g=x.pop().get('g',1.)
        w=F[n](*x); j=max(0,int(t*SR)); a[j:j+len(w)]+=w*g
    return np.tanh(a[:int(tot*SR)]*1.1)*.9
