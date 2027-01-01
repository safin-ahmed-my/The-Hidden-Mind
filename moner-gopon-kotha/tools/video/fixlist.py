import json
d='list';T=json.load(open(d+'/timing.json'))
t=[(0,1.82),(2.06,2.84),(3.68,5.48),(6.13,9.14),(9.42,11.06),(11.8,12.49),(13.52,14.43),(15.15,16.2),(16.95,19.07),(20.15,21.56),(22.37,25.96),(26.86,28.53),(29.48,30.65),(31.46,33.49),(34.53,37.73)]
for l,(a,b) in zip(T['lines'],t): l['a'],l['b']=a,b
json.dump(T,open(d+'/timing.json','w'),ensure_ascii=False)
T=json.load(open('fran/timing.json'));L=T['lines']
i=[k for k,l in enumerate(L) if l['t'].startswith('এক সপ্তাহ')][0]
for k,(a,b) in zip(range(i,i+4),[(24.0,25.6),(26.1,27.11),(27.75,28.65),(28.7,30.22)]): L[k]['a'],L[k]['b']=a,b
json.dump(T,open('fran/timing.json','w'),ensure_ascii=False)
