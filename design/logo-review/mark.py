import math
ORANGE="#E97832"; CHAR="#202321"; WHITE="#FFFFFF"

def f(n): return f"{n:.2f}".rstrip('0').rstrip('.')
def leaf(x,y,ang,L,w,tip=.5):
    """Rounded feather/leaf from (x,y) pointing at ang degrees."""
    a=math.radians(ang); c,s=math.cos(a),math.sin(a)
    def P(u,v): return (x+u*c-v*s, y+u*s+v*c)
    p0=P(0,0); c1=P(L*.25,-w*1.15); c2=P(L*.82,-w*.9); t=P(L,0)
    c3=P(L*.82,w*.9); c4=P(L*.25,w*1.15)
    return "M%s %sC%s %s %s %s %s %sC%s %s %s %s %s %sZ"%tuple(map(f,[*p0,*c1,*c2,*t,*c3,*c4,*p0]))

def dove(stroke=ORANGE, sw=2.6, simple=False):
    # 170 x 130 box, facing right. Body parts are unioned (outline drawn first, fill on top).
    body = [
        '<ellipse cx="102" cy="94" rx="54" ry="25" transform="rotate(-24 102 94)"/>',   # body
        '<circle cx="152" cy="58" r="12"/>',                                            # head
        '<path d="M139 62L152 56L157 66L146 86Z"/>',                                    # neck bridge
        '<path d="M160 49L178 56L161 63Z"/>',                                           # beak
    ]
    far=[(236,100,16),(247,104,16.5),(258,104,16),(269,96,15)]
    near=[(197,88,15),(208,96,16),(219,98,16),(230,92,15)]
    tail=[(146,54,10.5),(158,60,11),(170,54,10.5)]
    if simple:
        far=[(240,104,22),(258,106,22)]; near=[(200,92,22),(218,98,23)]; tail=[(152,58,14)]
    o=[]
    # far wing (behind everything)
    o.append('<g fill="#fff" stroke="%s" stroke-width="%s" stroke-linejoin="round" paint-order="stroke">'%(stroke,sw))
    for a,L,w in far: o.append('<path d="%s"/>'%leaf(114,80,a,L,w))
    o.append('</g>')
    # tail feathers
    o.append('<g fill="#fff" stroke="%s" stroke-width="%s" stroke-linejoin="round" paint-order="stroke">'%(stroke,sw))
    for a,L,w in tail: o.append('<path d="%s"/>'%leaf(66,108,a,L,w))
    o.append('</g>')
    # body silhouette: outline pass then fill pass
    o.append('<g fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round">%s</g>'%(stroke,stroke,sw*2+1,"".join(body)))
    o.append('<g fill="#fff">%s</g>'%"".join(body))
    # near wing (in front of body)
    o.append('<g fill="#fff" stroke="%s" stroke-width="%s" stroke-linejoin="round" paint-order="stroke">'%(stroke,sw))
    for a,L,w in near: o.append('<path d="%s"/>'%leaf(116,90,a,L,w))
    o.append('</g>')
    o.append('<circle cx="155" cy="55" r="2.4" fill="%s"/>'%CHAR)
    return "\n".join(o)

def olive(color=CHAR):
    o=['<g fill="%s" stroke="none">'%color]
    o.append('<path d="M170 61C170 76 158 90 140 98" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>'%color)
    for (x,y,a,L,w) in [(171,68,-18,15,4),(169,76,160,15,4),(163,84,-22,15,3.8),(155,90,158,14,3.6),(146,95,-24,13,3.2)]:
        o.append('<path d="%s"/>'%leaf(x,y,a,L,w))
    o.append('</g>')
    return "\n".join(o)

def icon_group(ring=CHAR, cx=120, cy=120, r=100, uid="a"):
    g=[]
    g.append('<clipPath id="g%s"><circle cx="%s" cy="%s" r="%s"/></clipPath>'%(uid,cx,cy,r))
    g.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(cx,cy,r,ORANGE))
    g.append('<g clip-path="url(#g%s)" fill="none" stroke="#fff" stroke-opacity=".24" stroke-width="2.2"><ellipse cx="120" cy="120" rx="44" ry="100"/><ellipse cx="120" cy="120" rx="80" ry="100"/><path d="M20 120H220M28 70H212M28 170H212"/></g>'%uid)
    g.append('<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="7"/>'%(cx,cy,r,ring))
    g.append('<g transform="translate(26,38) scale(.88)">%s%s</g>'%(dove(),olive()))
    # cross
    g.append('<g fill="%s"><rect x="162.5" y="146" width="11" height="56" rx="2.5"/><rect x="148" y="159" width="40" height="11" rx="2.5"/></g>'%CHAR)
    return "\n".join(g)

def icon_svg(ring=CHAR, uid="a"):
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-label="Shanthi Nilayam logo mark">\n%s\n</svg>'%icon_group(ring,uid=uid)

if __name__=="__main__":
    open("icon_v3.svg","w").write(icon_svg())
