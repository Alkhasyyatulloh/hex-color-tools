import argparse, colorsys
def parse_hex(value):
    v=value.strip().lstrip("#")
    if len(v)==3: v="".join(c*2 for c in v)
    if len(v)!=6: raise ValueError("expected #rgb or #rrggbb")
    return tuple(int(v[i:i+2],16) for i in (0,2,4))
def luminance(rgb):
    def chan(c):
        c=c/255
        return c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    r,g,b=(chan(c) for c in rgb); return 0.2126*r+0.7152*g+0.0722*b
def contrast(a,b):
    la,lb=sorted((luminance(a),luminance(b)),reverse=True)
    return (la+0.05)/(lb+0.05)
def main(argv=None):
    p=argparse.ArgumentParser(description="HEX color tools")
    p.add_argument("color"); p.add_argument("--against",default="#ffffff")
    a=p.parse_args(argv)
    rgb=parse_hex(a.color); other=parse_hex(a.against)
    h,l,s=colorsys.rgb_to_hls(*(c/255 for c in rgb))
    ratio=contrast(rgb,other)
    print(f"RGB: {rgb}  HSL: {round(h*360)}, {round(s*100)}%, {round(l*100)}%")
    print(f"Contrast vs {a.against}: {ratio:.2f}:1 "
          f"({'AAA' if ratio>=7 else 'AA' if ratio>=4.5 else 'below AA'})")
    best="#000000" if contrast(rgb,(0,0,0))>contrast(rgb,(255,255,255)) else "#ffffff"
    print("Better text color on this background:",best)
    return 0
if __name__=="__main__": raise SystemExit(main())
