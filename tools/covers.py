import json,re,time,urllib.parse,urllib.request,os,sys
from common import records
UA="VinylSite/0.4 (harry@loanpronto.com)"
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","covers")
def get(url,js=True,tries=5):
    for i in range(tries):
        try:
            r=urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":UA}),timeout=40)
            return json.load(r) if js else r.read()
        except Exception as e:
            err=e; time.sleep(2+i*2)
    return None
def norm(s): return re.sub(r"[^a-z0-9]","",s.lower().replace("&","and"))
# manual title/artist overrides for search
Q={
 "the-isley-brothers-the-heat-is-on":("The Isley Brothers","The Heat Is On"),
 "silk-sonic-bruno-mars-anderson-paak-an-evening-with-silk-sonic":("Silk Sonic","An Evening with Silk Sonic"),
 "eddie-vedder-into-the-wild-soundtrack":("Eddie Vedder","Into the Wild"),
 "barbra-streisand-kris-kristofferson-a-star-is-born-soundtrack":("Barbra Streisand","A Star Is Born"),
 "metallica-san-francisco-symphony-s-m2":("Metallica","S&M2"),
 "waylon-jennings-willie-nelson-jessi-colter-wanted-the-outlaws":("","Wanted! The Outlaws"),
 "black-sabbath-featuring-tony-iommi-seventh-star":("Black Sabbath","Seventh Star"),
 "roy-ayers-ubiquity-a-tear-to-a-smile":("Roy Ayers Ubiquity","A Tear to a Smile"),
 "roy-ayers-ubiquity-everybody-loves-the-sunshine":("Roy Ayers Ubiquity","Everybody Loves the Sunshine"),
}
def main():
  res={}
  if os.path.exists("covers.json"): res=json.load(open("covers.json"))
  for r in records():
      rid=r['id']
      if rid in res and res[rid].get('file'): continue
      a,t=Q.get(rid,(r['artist'],r['title']))
      if a=="Various Artists": a=""
      t2=t.split(" / ")[0]
      q='releasegroup:"%s"'%t2.replace('"','')+(' AND artist:"%s"'%a if a else '')
      d=get("https://musicbrainz.org/ws/2/release-group/?fmt=json&limit=6&query="+urllib.parse.quote(q)); time.sleep(1.1)
      cands=(d or {}).get('release-groups',[])
      got=None
      for c in cands:
          if norm(t2)[:12] not in norm(c['title']) and norm(c['title'])[:12] not in norm(t2): continue
          img=get("https://coverartarchive.org/release-group/%s/front-500"%c['id'],js=False,tries=2)
          if img and len(img)>3000:
              open(f"{OUT}/{rid}.jpg","wb").write(img)
              got=dict(file=f"covers/{rid}.jpg",src="caa",mbid=c['id'],mbtitle=c['title'],mbartist=' '.join(x.get('name','') for x in c.get('artist-credit',[]) if isinstance(x,dict)),date=c.get('first-release-date'))
              break
      if not got:
          it=get("https://itunes.apple.com/search?entity=album&limit=10&term="+urllib.parse.quote((a+" "+t2).strip()))
          for c in (it or {}).get('results',[]):
              if norm(t2)[:10] in norm(c['collectionName']) and (not a or norm(a.split(' ')[0]) in norm(c['artistName'])):
                  img=get(c['artworkUrl100'].replace('100x100bb','600x600bb'),js=False,tries=2)
                  if img:
                      open(f"{OUT}/{rid}.jpg","wb").write(img)
                      got=dict(file=f"covers/{rid}.jpg",src="itunes",mbtitle=c['collectionName'],mbartist=c['artistName'],date=c.get('releaseDate','')[:10]); break
      res[rid]=got or {}
      print(rid,'->',(got or {}).get('src'),(got or {}).get('mbartist'),'|',(got or {}).get('mbtitle'),(got or {}).get('date'),flush=True)
      json.dump(res,open("covers.json","w"),indent=1)

if __name__=="__main__": main()
