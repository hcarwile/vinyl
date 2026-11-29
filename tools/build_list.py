import csv,re,os
from set01 import SET01
from set02 import SET02
SETS=[SET01,SET02]   # append SET03 etc. here
ALL=[]
seen=set()
for n,S in enumerate(SETS,1):
    for r in S:
        k=(re.sub(r"[^a-z0-9]","",r[0].lower()),re.sub(r"[^a-z0-9]","",r[1].lower()))
        if k in seen: print("DUP skipped:",r); continue
        seen.add(k); ALL.append(r+(str(n),))
def key(r):
    a=r[0]
    va = a=="Various Artists"
    a=re.sub(r"^the\s+","",a,flags=re.I).lower()
    return (va, a, r[1].lower())
rows=sorted(ALL,key=key)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","collection-list.csv"),"w",newline="") as f:
    w=csv.writer(f); w.writerow(["Artist","Title","Year","Format/notes","Genre","Set"])
    for r in rows: w.writerow(r)
confirm = [
 "Jay-Z – still unverified: listed as \"Vol. 3... Life and Times of S. Carter\" (1999); no other Jay-Z volume turned up in set 2.",
 "G. Katsaros – \"Greece\" (tourist-board promo). There is also a \"Greece – The New Place\"; check which title is on the cover.",
 "50 Stars! 50 Hits! Of Country Music – matched to the 1966 Starday 2-LP set. Does the label say Starday / Great Country Music, or something else?",
 "Hits of the 30's (RCA Camden) – matched to CAL 370; year not confirmed.",
 "Tele House \"Greatest Hits of the Century\" Vol. 1 (30's) and Vol. 2 (40's) – years approximate (late '70s).",
 "Super 70's (RCA Special Products) – the matched release is a 2-LP set. Confirm it's 2 records.",
]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","collection-list.md"),"w") as f:
    f.write("# Harry & Jenna's Records: master list\n\n")
    f.write(f"{len(rows)} records (sets 1–2 of several). Sorted by artist, ignoring \"The\"; Various Artists at the end. (?) = needs a quick check.\n\n")
    f.write("| # | Artist | Title | Year | Format / notes | Genre |\n|---|---|---|---|---|---|\n")
    for i,r in enumerate(rows,1):
        f.write("| %d | %s |\n"%(i," | ".join(x.replace("|","/") for x in r[:5])))
    f.write("\n## To confirm\n\n"+"".join(f"- {c}\n" for c in confirm))
print(len(rows))
