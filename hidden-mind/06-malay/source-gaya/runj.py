import sys; from say import say; from scripts_j import S
for v in S:
    for i,t in enumerate(S[v]): 
        for k in range(2):
            say(t,f'{v}_{i}.wav',seed=11)
            import os
            if os.path.exists(f'{v}_{i}.wav'): break
print('ALL',flush=True)
