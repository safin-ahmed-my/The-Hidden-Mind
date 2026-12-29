# Malay voice for a long script module: runx.py scripts_m6 [seed]
import sys,importlib,os; from say import say
S=importlib.import_module(sys.argv[1]).S; sd=int(sys.argv[2]) if len(sys.argv)>2 else 11
for v,(x,l) in S.items():
    for i,t in enumerate(l):
        for k in range(3):
            if os.path.exists(f'{v}_{i}.wav'): break
            try: say(t,f'{v}_{i}.wav',seed=sd)
            except Exception as e: print('ERR',v,i,repr(e)[:120],flush=True)
print('ALL',flush=True)
