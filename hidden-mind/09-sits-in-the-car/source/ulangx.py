# ulangx.py scripts_m6 id:seed ... : record again to <id>_n.wav, then replace
import sys,importlib,os; from say import say
S=importlib.import_module(sys.argv[1]).S
for x in sys.argv[2:]:
    c,s=x.split(':'); v,i=c.split('_'); n=f'{c}_n{s}.wav'; say(S[v][1][int(i)],n,seed=int(s))
    if os.path.exists(n): os.replace(f'{c}.wav',f'{c}_old.wav') if os.path.exists(f'{c}.wav') else 0; os.replace(n,f'{c}.wav')
print('ULANG',flush=True)
