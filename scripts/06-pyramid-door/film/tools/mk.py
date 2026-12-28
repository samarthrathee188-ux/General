import sys,json
sys.path.insert(0,'/home/user/General/scripts/06-pyramid-door/film')
import shots
from pathlib import Path
out,*n=sys.argv[1:]
Path(out).mkdir(parents=True,exist_ok=True)
shots.SHOTS['t1']=('giza','test',167.1626,172.7245)
names=[k for k,v in shots.SHOTS.items() if v[0]=='giza' and ((not n and k!='t1') or k in n or k.rstrip('abcdef') in n)]
Path(out,'timing.json').write_text(json.dumps(shots.build('/tmp/claude-0/s/475399372586/scratchpad/pyr/v7',names)))
