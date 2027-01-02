import json
def f(d,m):
    T=json.load(open(d+'/timing.json'))
    for i,(a,b) in m.items(): T['lines'][i]['a'],T['lines'][i]['b']=a,b
    assert all(x['b']<=y['a']+.01 for x,y in zip(T['lines'],T['lines'][1:])),d
    json.dump(T,open(d+'/timing.json','w'),ensure_ascii=False); print(d,T['dur'])
f('duijon',{0:(0,1.9),1:(1.95,4.09),2:(4.39,5.25),3:(6.24,7.59),4:(7.75,10.04)})
f('spot',{8:(14.95,15.99),9:(16.07,17.44),10:(18.27,19.4),11:(19.49,20.6),12:(20.65,21.83)})
f('bichi',{3:(5.76,8.54),4:(8.95,9.86),21:(44.96,46.3),22:(46.35,48.6),23:(48.69,50.32)})
f('jome',{8:(20.78,22.4),9:(22.45,24.66)})
f('napa',{0:(0,1.38),1:(1.42,2.67)})
