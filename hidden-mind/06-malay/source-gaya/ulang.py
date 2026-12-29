# waits for the main batch, then records the unclear clips again: ulang.py id:seed ...
import sys,time,os; from say import say; from scripts_j import S
while 'ALL' not in open('runj.log').read(): time.sleep(3)
for x in sys.argv[1:]:
    c,s=x.split(':'); v,i=c.split('_'); say(S[v][int(i)],f'{c}.wav',seed=int(s))
print('ALL',flush=True)
