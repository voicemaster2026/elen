from math import *
import cairo
from functools import lru_cache
ink="f5fbff"; pale="abc5d4"; teal="56e1ce"; red="ff826b"; gold="ffd185"; blue="80c4da"; bg="081627"; purple='ba9eff'
def clip(x):return max(0.,min(x,1.))
def ease(x):
    u=clip(x);return u*u*(3-2*u)
@lru_cache(None)
def rgb(code):return tuple(int(code[i:i+2],16)/255 for i in [0,2,4])
def paint(c,col,a=1):c.set_source_rgba(*rgb(col),clip(a))
def disk(c,x,y,r,col,a=1):
    c.arc(x,y,r,0,tau);paint(c,col,a);c.fill()
def glow(c,x,y,r,col,a=1):
    if a<.002:return
    g=cairo.RadialGradient(x,y,0,x,y,r)
    for k,v in [(0,1),(.26,.65),(.67,.14),(1,0)]:g.add_color_stop_rgba(k,*rgb(col),a*v)
    c.rectangle(x-r,y-r,2*r,2*r);c.set_source(g);c.fill()
def stroke(c,col,w,a=1):
    paint(c,col,a);c.set_line_width(w);c.stroke()
def line(c,pts,color,w,a=1):
    c.move_to(*pts[0])
    for xy in pts[1:]:c.line_to(*xy)
    stroke(c,color,w,a)
def string(c,s,x,y,n,col=ink,bold=0,anchor=0,a=1,w=0):
    c.select_font_face('Adwaita Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(n)
    size=c.text_extents(s).x_advance
    if w and size>w:c.set_font_size(n*w/size);size=c.text_extents(s).x_advance
    c.move_to(x-size*anchor,y);paint(c,col,a);c.show_text(s);c.new_path()
def pulse(c,x,y,color,p=1,r=8):
    glow(c,x,y,r*4.8,color,.59*p);disk(c,x,y,r,color,p)
    disk(c,x,y,.54*r,"fff9eb",p)
