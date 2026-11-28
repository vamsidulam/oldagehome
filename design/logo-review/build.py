import sys
sys.path.insert(0,'.')
from mark import *
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

_fonts={}
def font(w):
    if w not in _fonts:
        _fonts[w]=instantiateVariableFont(TTFont('Montserrat.ttf'),{'wght':w},inplace=False)
    return _fonts[w]
def text_w(txt,size,w,track):
    F=font(w); cmap=F.getBestCmap(); hm=F['hmtx']; upm=F['head'].unitsPerEm; sc=size/upm
    return sum(hm[cmap[ord(c)]][0]*sc+track*size for c in txt)-track*size
def text_path(txt,size,w,track,x,y,anchor='start'):
    F=font(w); cmap=F.getBestCmap(); gs=F.getGlyphSet(); hm=F['hmtx']; upm=F['head'].unitsPerEm; sc=size/upm
    width=text_w(txt,size,w,track)
    if anchor=='middle': x-=width/2
    elif anchor=='end': x-=width
    pen=SVGPathPen(gs,ntos=lambda v:("%.2f"%v).rstrip('0').rstrip('.'))
    cx=x
    for c in txt:
        g=cmap[ord(c)]
        gs[g].draw(TransformPen(pen,(sc,0,0,-sc,cx,y)))
        cx+=hm[g][0]*sc+track*size
    return pen.getCommands(), width

NAME="SHANTHI NILAYAM"; SUB="BONAKAL"; TAG="SERVICE TO HUMANITY IS SERVICE TO GOD."
def T(txt,size,w,track,x,y,fill,anchor='start'):
    d,wd=text_path(txt,size,w,track,x,y,anchor)
    return '<path fill="%s" d="%s"/>'%(fill,d)

def wrap(vb,inner,label):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" role="img" aria-label="%s">\n<title>%s</title>\n%s\n</svg>\n'%(vb,label,label,inner)

LABEL="Shanthi Nilayam Bonakal. Service to humanity is service to God."
def icon(ring=CHAR,uid="i"): return icon_group(ring,uid=uid)

def horizontal(onDark=False, uid="h"):
    ring = WHITE if onDark else CHAR
    # band behind the globe
    cx0=244; cx1=744
    mid=(cx0+cx1)/2
    band=('<clipPath id="b%s"><rect x="150" y="58" width="594" height="132" rx="22"/></clipPath>'
          '<g clip-path="url(#b%s)"><rect x="150" y="58" width="594" height="92" fill="%s"/><rect x="150" y="150" width="594" height="40" fill="#fff"/></g>'
          '<rect x="151.5" y="59.5" width="591" height="129" rx="21" fill="none" stroke="%s" stroke-width="3"/>')%(uid,uid,ORANGE,ORANGE)
    txt=T(NAME,36,800,.012,mid,96,"#fff","middle")+T(SUB,36,800,.012,mid,134,"#fff","middle")+T(TAG,15.2,600,.045,mid,175.5,CHAR,"middle")
    return wrap("0 0 750 240",band+"\n"+icon(ring,uid)+"\n"+txt,LABEL)

def icon_only(onDark=False,uid="o"):
    return wrap("0 0 240 240",icon(WHITE if onDark else CHAR,uid),"Shanthi Nilayam logo mark")

def header(uid="hd"):
    # icon + wordmark, for light backgrounds
    ic='<g transform="translate(0,0) scale(.5)">%s</g>'%icon(CHAR,uid)
    n=T(NAME,31,800,.05,142,52,CHAR)+T(SUB,17,700,.34,143,84,"#B14F17")
    return wrap("0 0 500 120",'<g transform="translate(0,0)">'+ic+'</g>'+n,"Shanthi Nilayam Bonakal")

def footer(uid="ft"):
    ic='<g transform="scale(.5)">%s</g>'%icon(WHITE,uid)
    n=T(NAME,31,800,.05,142,46,"#FFF9F1")+T(SUB,17,700,.34,143,78,ORANGE)+T(TAG,10.6,600,.07,143,106,"#FFF9F1")
    return wrap("0 0 610 120",ic+n,LABEL)

def favicon():
    g=[]
    g.append('<circle cx="120" cy="120" r="112" fill="%s"/>'%ORANGE)
    g.append('<circle cx="120" cy="120" r="106" fill="none" stroke="%s" stroke-width="12"/>'%CHAR)
    g.append('<g transform="translate(22,34) scale(.95)">%s</g>'%dove(sw=3.4,simple=True))
    g.append('<g fill="%s"><rect x="158" y="142" width="18" height="62" rx="4"/><rect x="140" y="160" width="54" height="18" rx="4"/></g>'%CHAR)
    return wrap("0 0 240 240","\n".join(g),"Shanthi Nilayam")

if __name__=="__main__":
    import os
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    files={
     "shanthi-nilayam-logo-horizontal.svg":horizontal(),
     "shanthi-nilayam-logo-horizontal-on-dark.svg":horizontal(True,"hd2"),
     "shanthi-nilayam-icon.svg":icon_only(),
     "shanthi-nilayam-icon-on-dark.svg":icon_only(True,"o2"),
     "shanthi-nilayam-logo-header.svg":header(),
     "shanthi-nilayam-logo-footer.svg":footer(),
     "favicon.svg":favicon(),
    }
    for k,v in files.items(): open(os.path.join(out,k),"w").write(v)
    print(list(files))
