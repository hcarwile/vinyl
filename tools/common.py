import re,unicodedata
from set01 import SET01
from set02 import SET02
def slug(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    s=re.sub(r"\(\?\)","",s); s=re.sub(r"[^a-z0-9]+","-",s).strip('-')
    return s
def records():
    out=[];seen=set()
    for n,S in enumerate([SET01,SET02],1):
        for a,t,y,f,g in S:
            k=(slug(a),slug(t))
            if k in seen: continue
            seen.add(k)
            rid=(slug(a)[:30]+'-'+slug(t)[:40]).strip('-')
            out.append(dict(id=rid,artist=a,title=t.replace(' (?)',''),uncertain='(?)' in t,year=y,format=f,genre=g,set=n))
    return out
if __name__=="__main__":
    for r in records(): print(r['id'])
