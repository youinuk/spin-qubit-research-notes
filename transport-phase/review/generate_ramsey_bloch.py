#!/usr/bin/env python3
"""Generate the static, right-handed Ramsey Bloch SVGs with Python 3 only.

All arrow endpoints and pulse paths come from Rodrigues rotations. This is
an educational geometry calculation, not a device simulation or waveform.
"""
from __future__ import annotations
import argparse
from html import escape
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

PI = math.pi
X, Y, Z = (1., 0., 0.), (0., 1., 0.), (0., 0., 1.)

def dot(a, b):
    return sum(x*y for x,y in zip(a,b))

def scale(a, s):
    return tuple(x*s for x in a)

def add(a, b):
    return tuple(x+y for x,y in zip(a,b))

def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

def unit(a):
    return scale(a, 1/math.sqrt(dot(a,a)))

def rot(v, axis, t):
    return add(add(scale(v,math.cos(t)),scale(cross(axis,v),math.sin(t))),scale(axis,dot(axis,v)*(1-math.cos(t))))

CAMERA = unit((4.,4.,3.))
RIGHT = unit(cross(Z,CAMERA))
UP = cross(CAMERA,RIGHT)


def generate():
    checks=0
    def eq(a,b,label):
        nonlocal checks
        if isinstance(a,(float,int)): a=(a,)
        if isinstance(b,(float,int)): b=(b,)
        if len(a)!=len(b) or any(abs(x-y)>1e-12 for x,y in zip(a,b)):
            raise AssertionError(f'{label}: {a} != {b}')
        checks+=1
    eq(cross(X,Y),Z,'physical frame')
    eq(cross(RIGHT,UP),CAMERA,'camera frame')
    for a,b in [(RIGHT,UP),(UP,CAMERA),(RIGHT,CAMERA)]: eq(dot(a,b),0,'orthogonal camera')
    for a,b,c in [(Y,X,Z),(Z,Y,X),(X,Z,Y)]: eq(rot(a,b,PI/2),c,'right-hand cyclic rotation')
    initial=Z; prepared=rot(initial,Y,PI/2); incoming=rot(prepared,Z,PI/3); s=math.sqrt(3)/2
    eq(prepared,X,'preparation');eq(incoming,(.5,s,0),'free evolution')
    cases=[(0,Y,-PI/2,'Ry(−90°)','+x',(0,s,.5),60),
           (90,X,PI/2,'Rx(+90°)','+y',(.5,0,s),30),
           (180,Y,PI/2,'Ry(+90°)','−x',(0,s,-.5),120),
           (270,X,-PI/2,'Rx(−90°)','−y',(.5,0,-s),150)]
    results=[]
    for deg,axis,t,pulse,direction,target,polar in cases:
        a=deg*PI/180;n=(math.cos(a),math.sin(a),0)
        result=rot(incoming,axis,t);p=(1+result[2])/2
        eq(result,target,'rotation');eq(rot(n,axis,t),Z,'analysis direction to +z')
        eq(math.degrees(math.acos(result[2])),polar,'polar angle')
        for phi in (-3,-1,0,PI/3,PI,5):
            actual=rot((math.cos(phi),math.sin(phi),0),axis,t)
            eq(dot(actual,actual),1,'norm');eq(actual[2],math.cos(phi-a),'analysis probability')
        results.append(dict(alpha=deg,axis=axis,t=t,pulse=pulse,direction=direction,vector=target,result=result,polar=polar,p_up=p))
    p=[c['p_up'] for c in results];eq(math.atan2(p[1]-p[3],p[0]-p[2]),PI/3,'quadrature phase')
    a=(dot(X,RIGHT),dot(X,UP));b=(dot(Y,RIGHT),dot(Y,UP))
    eq(a[0]*b[1]-a[1]*b[0],dot(Z,CAMERA),'screen orientation')
    def f(v): return f'{0 if abs(v)<.0005 else v:.2f}'
    def tx(x,y,t,size=14,anchor='middle',color='#18283c',bold=False):
        weight=' font-weight="700"' if bold else ''
        return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{weight}>{escape(str(t),quote=False)}</text>'
    def line(a,b,stroke,w=1,extra=''):
        return f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="{stroke}" stroke-width="{w}" {extra}/>'
    def marker(id,color):
        return f'<marker id="{id}" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L7 3.5 L0 7 Z" fill="{color}"/></marker>'
    def svg(w,h,title,body):
        defs=marker('axis','#66788b')+marker('state','#2563eb')+marker('rotation','#b45309')
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}"><title>{escape(title)}</title><rect width="{w}" height="{h}" rx="12" fill="white"/><defs>{defs}</defs><g font-family="Arial, sans-serif" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>\n'
    def circle_points(a,b):
        return [add(scale(a,math.cos(i*PI/48)),scale(b,math.sin(i*PI/48))) for i in range(97)]
    def sphere(cx,cy,r,v,previous=None,rotation_axis=None,t=0,projection=False):
        def p(v):return (cx+r*dot(v,RIGHT),cy-r*dot(v,UP))
        def pp(vs):return ' '.join(','.join(map(f,p(v))) for v in vs)
        out=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#f8fafc" stroke="#9aabba" stroke-width="1.2"/>'
        def poly(group,vis):
            color='#b8c6d4' if vis else '#cbd5e1';dash='' if vis else 'stroke-dasharray="3 4"'
            return f'<polyline points="{pp(group)}" fill="none" stroke="{color}" stroke-width="1" {dash}/>'
        for pts in (circle_points(X,Y),circle_points(X,Z),circle_points(Y,Z)):
            group=[pts[0]];vis=dot(pts[0],CAMERA)>=0
            for i in range(1,len(pts)):
                vv=dot(pts[i],CAMERA)>=0
                if vv!=vis:
                    group.append(pts[i]);out+=poly(group,vis);group=[pts[i-1],pts[i]];vis=vv
                else:group.append(pts[i])
            out+=poly(group,vis)
        for i,e in enumerate((X,Y,Z)):
            ep=p(scale(e,1.15));em=p(scale(e,-1.08));lab=p(scale(e,1.25))
            out+=line(em,(cx,cy),'#9aaaba',.9,'stroke-dasharray="3 4"')+line((cx,cy),ep,'#66788b',1.1,'marker-end="url(#axis)"')
            out+=tx(lab[0],lab[1]+(-3 if i==2 else 5),'+'+'xyz'[i],12,('end','start','middle')[i],'#40546a',True)
        if previous is not None:
            out+=line((cx,cy),p(previous),'#8393a5',2,'stroke-dasharray="5 4"')
            arc=[rot(previous,rotation_axis,t*i/60) for i in range(61)]
            eq(arc[-1],v,'rotation path endpoint')
            out+=f'<polyline points="{pp(arc)}" fill="none" stroke="#b45309" stroke-width="2.4" opacity="0.9"/>'
            out+=line(p(arc[40]),p(arc[47]),'#b45309',2.5,'marker-end="url(#rotation)"')
        if projection:
            zp=p((0,0,v[2]));out+=line(p(v),zp,'#0f766e',1.6,'stroke-dasharray="4 4"')+line((cx,cy),zp,'#0f766e',2.1)
            out+=f'<circle cx="{f(zp[0])}" cy="{f(zp[1])}" r="3" fill="#0f766e"/>'
        end=p(v);out+=line((cx,cy),end,'#2563eb',3.4,'marker-end="url(#state)"')
        return out+f'<circle cx="{f(end[0])}" cy="{f(end[1])}" r="3.2" fill="#2563eb"/>'
    def panel(x,y,w,h):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="#fff" stroke="#d7e0ea"/>'
    def legend(x,y,analysis=False):
        out=line((x,y),(x+27,y),'#2563eb',3,'marker-end="url(#state)"')+tx(x+34,y+4,'state after step',12,'start')
        out+=line((x+164,y),(x+191,y),'#8393a5',2,'stroke-dasharray="5 4"')+tx(x+198,y+4,'state before pulse',12,'start')
        out+=line((x+350,y),(x+377,y),'#b45309',2.4,'marker-end="url(#rotation)"')+tx(x+384,y+4,'rotation path',12,'start')
        if analysis:out+=line((x+500,y),(x+527,y),'#0f766e',2,'stroke-dasharray="4 4"')+tx(x+534,y+4,'z component',12,'start')
        return out
    prep=tx(22,30,'Ramsey preparation: the same input for every analysis setting',20,'start','#18283c',True)+tx(22,51,'Fixed right-handed view from (4, 4, 3); all rotations use the same x, y, z frame.',13,'start','#526477')
    steps=[('1  Initialize','+z = (0, 0, 1)',initial,None,None,0),('2  First pulse: Ry(+90°)','+x = (1, 0, 0)',prepared,initial,Y,PI/2),('3  Free evolution: Rz(+60°)','r = (0.500, 0.866, 0)',incoming,prepared,Z,PI/3)]
    for i,(label,detail,v,prev,axis,t) in enumerate(steps):
        x=18+308*i;prep+=panel(x,65,292,285)+tx(x+146,89,label,14,'middle','#18283c',True)+sphere(x+146,210,89,v,prev,axis,t)+tx(x+146,331,detail,14)
    prep+=legend(34,378)+tx(22,406,'Educational geometry, not an experimental control waveform. Camera and state paths are computed in 3D.',12,'start','#526477')
    analysis=tx(22,30,'Four analysis settings: identical free evolution, different second pulses',20,'start','#18283c',True)+tx(22,51,'Incoming state r = (0.500, 0.866, 0); no intermediate measurement. Same camera as preparation.',13,'start','#526477')
    for i,c in enumerate(results):
        x=18+462*(i%2);y=64+310*(i//2)
        analysis+=panel(x,y,444,296)+tx(x+222,y+23,f"α = {c['alpha']}°   |   {c['pulse']}   |   measure {c['direction']}",15,'middle','#18283c',True)
        analysis+=sphere(x+222,y+137,88,c['result'],incoming,c['axis'],c['t'],True)
        coords=', '.join('0' if abs(v)<1e-12 else f'{v:.3f}' for v in c['vector'])
        analysis+=tx(x+222,y+249,f"r′ = ({coords})  |  polar angle {c['polar']}°",14)
        p=c['p_up'];analysis+=tx(x+222,y+273,f'P↑ = {100*p:.2f}%   /   P↓ = {100*(1-p):.2f}%',15,'middle','#0f766e',True)
    analysis+=legend(32,702,True)+tx(22,730,'Dashed gray: before the second pulse. Blue: coherent state before the final z readout.',12,'start','#526477')
    return {'02_bloch_preparation_right_hand.svg':svg(960,420,'Right-handed Bloch sphere: Ramsey preparation and free evolution',prep),'02_bloch_analysis_right_hand.svg':svg(960,744,'Right-handed Bloch sphere: four analysis pulses and probabilities',analysis)},checks,[{k:c[k] for k in ('alpha','vector','p_up')} for c in results]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=Path(__file__).resolve().parent/'figures')
    parser.add_argument('--check',action='store_true',help='Require exact equality with existing generated SVG files')
    args=parser.parse_args();files,checks,probabilities=generate()
    if not args.check:args.output_dir.mkdir(parents=True,exist_ok=True)
    for name,svg in files.items():
        ET.fromstring(svg);p=args.output_dir/name;data=svg.encode('utf-8')
        if args.check:
            if p.read_bytes()!=data:raise ValueError(f'SVG differs: {p}')
        else:p.write_bytes(data)
    print(json.dumps(dict(checks=checks,probabilities=probabilities,figures=list(files),mode='check' if args.check else 'generation'),indent=2))

if __name__=='__main__':main()
