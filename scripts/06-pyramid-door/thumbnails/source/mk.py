# mk.py <out dir> <shot...>  a timing.json with these shots and not one word on the screen
import sys,json
from pathlib import Path
sys.path.insert(0,'/home/user/General/scripts/06-pyramid-door/film');sys.dont_write_bytecode=True
import shots as H
v=Path(sys.argv[1]);v.mkdir(parents=True,exist_ok=True);(v/'v').mkdir(exist_ok=True)
(v/'v/timing.json').write_text(Path('/home/user/General/scripts/06-pyramid-door/film/timing-v7.json').read_text())
j=H.build(v/'v',sys.argv[2:])
for b in j['beats']:
    for l in b['lines']: l['caps']=[]
j.update(titles=[],account=[],clean=[[0,9999]])
(v/'timing.json').write_text(json.dumps(j))
