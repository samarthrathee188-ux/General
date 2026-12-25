import json,urllib.request,re,sys,html
from concurrent.futures import ThreadPoolExecutor as E
get=lambda u,t=25:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8.5'}),timeout=t).read()
def iss(d):
    for _ in range(2):
        try: return d,json.loads(get(f'https://www.loc.gov/item/sn83045462/{d}/ed-1/?fo=json'))
        except Exception as e: err=str(e)[:50]
    return d,None
J=[]
with E(4) as ex:
    for d,j in ex.map(iss,sys.argv[2].split(',')):
        if not j: print(d,'no answer');continue
        fs=j['resources'][0]['files'];print(d,len(fs),'pages')
        for i,f in enumerate(fs[:int(sys.argv[3])]):
            x=next((q['url'] for q in f if q.get('mimetype')=='text/xml'),None);im=next((q['info'] for q in f if q.get('info')),'')
            if x: J.append((d,i+1,x,im.replace('/info.json','')))
def pg(a):
    try: return a,html.unescape(' '.join(re.findall(r'<String [^>]*CONTENT="([^"]*)"',get(a[2]).decode('utf8','ignore'))))
    except Exception: return a,''
out={}
with E(6) as ex:
    for a,t in ex.map(pg,J):
        n=len(re.findall(sys.argv[1],t))
        if n: out[f'{a[0]}_p{a[1]}']=dict(text=t,iiif=a[3]);i=re.search(sys.argv[1],t).start();print(a[0],'p',a[1],'x',n,'|',t[max(0,i-80):i+260].replace('\n',' '))
json.dump(out,open(sys.argv[4],'w'))
