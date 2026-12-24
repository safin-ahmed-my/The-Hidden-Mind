import sys; from say import say; from scripts_b import S
for v in sys.argv[1:]:
    for i,t in enumerate(S[v]): say(t,f'{v}_{i}.wav',seed=11)
