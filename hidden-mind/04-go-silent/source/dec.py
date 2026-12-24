import json,sys,base64,subprocess
n,f=sys.argv[1:]
r=open(f).read(); d,_=json.JSONDecoder().raw_decode(r[r.index('{'):])
b=d['results'][0]; print(b['status'],list(b['body'].keys()) if isinstance(b['body'],dict) else str(b['body'])[:300])
b=b['body']; open(f'a{n}.mp3','wb').write(base64.b64decode(b['audio_base64']))
a=b.get('alignment') or b.get('normalized_alignment'); json.dump(a,open(f'a{n}.json','w'))
c=a['characters'];s=a['character_start_times_seconds'];e=a['character_end_times_seconds']
print(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'a{n}.mp3'],text=True).strip(),len(c),e[-1],''.join(c)[:60],s[:12])
