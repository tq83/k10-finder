from common import *
from bs4 import BeautifulSoup
import sys

def seg(name,start,end=None,limit=3000):
 s=open(D+"/cands/"+name+".html").read()
 t=text(s)
 i=t.find(start)
 if i<0:
  print("NOT FOUND",name,start);return
 j=t.find(end,i+len(start)) if end else -1
 print("\n==",name,":",t[i:(j if j>=0 else i+limit)][:limit])

def cdesc(name,limit=3500):
 s=open(D+"/cands/"+name+".html").read()
 t=text(s)
 i=t.find("Vehicle Description")
 j=t.find("Listing ID:",i)
 print("\n==",name,":",t[i:j][:limit])
 print("DETAILS:",t[j:j+700].split("View Our Listings")[0])

if __name__=="__main__":
 for n in sys.argv[1:]:cdesc(n)
