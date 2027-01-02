#!/usr/bin/env node
/** Deterministic educational SVG generator. The same right-handed Rodrigues rotation
 * computes every arrow and every trajectory. No experimental waveform is inferred.
 * Run: node generate_ramsey_bloch.mjs --output-dir <directory> or --check.
 */
import {mkdirSync,readFileSync,writeFileSync} from "node:fs";
import {join,dirname} from "node:path";
import {fileURLToPath} from "node:url";

function generate(){
  const pi=Math.PI, X=[1,0,0],Y=[0,1,0],Z=[0,0,1];
  const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  const scale=(a,s)=>a.map(v=>v*s), add=(a,b)=>a.map((v,i)=>v+b[i]);
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
  const unit=a=>scale(a,1/Math.sqrt(dot(a,a)));
  const rot=(v,axis,t)=>add(add(scale(v,Math.cos(t)),scale(cross(axis,v),Math.sin(t))),scale(axis,dot(axis,v)*(1-Math.cos(t))));
  const camera=unit([4,4,3]), right=unit(cross(Z,camera)), up=cross(camera,right);
  let checks=0;
  const eq=(a,b,label)=>{const A=Array.isArray(a)?a:[a],B=Array.isArray(b)?b:[b];if(A.length!==B.length||A.some((v,i)=>Math.abs(v-B[i])>1e-12))throw Error(label+": "+A+" != "+B);checks++;};
  eq(cross(X,Y),Z,"right-handed physical frame");
  eq(cross(right,up),camera,"right-handed camera");
  eq(dot(right,up),0,"orthogonal camera");eq(dot(up,camera),0,"orthogonal camera");eq(dot(right,camera),0,"orthogonal camera");
  eq(rot(Y,X,pi/2),Z,"+Rx");eq(rot(Z,Y,pi/2),X,"+Ry");eq(rot(X,Z,pi/2),Y,"+Rz");
  const initial=Z, prepared=rot(initial,Y,pi/2), incoming=rot(prepared,Z,pi/3), s=Math.sqrt(3)/2;
  eq(prepared,X,"preparation");eq(incoming,[.5,s,0],"free evolution");
  const cases=[{a:0,axis:Y,t:-pi/2,pulse:"Ry(−90°)",direction:"+x",target:[0,s,.5],polar:60},{a:90,axis:X,t:pi/2,pulse:"Rx(+90°)",direction:"+y",target:[.5,0,s],polar:30},{a:180,axis:Y,t:pi/2,pulse:"Ry(+90°)",direction:"−x",target:[0,s,-.5],polar:120},{a:270,axis:X,t:-pi/2,pulse:"Rx(−90°)",direction:"−y",target:[.5,0,-s],polar:150}];
  for(const c of cases){
    const a=c.a*pi/180,n=[Math.cos(a),Math.sin(a),0];
    c.result=rot(incoming,c.axis,c.t);c.p=(1+c.result[2])/2;
    eq(c.result,c.target,"cardinal rotation "+c.a);eq(rot(n,c.axis,c.t),Z,"measurement direction to +z "+c.a);
    eq(Math.acos(c.result[2])*180/pi,c.polar,"polar angle "+c.a);
    for(const phi of [-3,-1,0,pi/3,pi,5]){
      const v=[Math.cos(phi),Math.sin(phi),0];
      const actual=rot(v,c.axis,c.t);
      eq(dot(actual,actual),1,"norm conservation");
      eq(actual[2],Math.cos(phi-a),"analysis probability");
    }
  }
  eq(Math.atan2(cases[1].p-cases[3].p,cases[0].p-cases[2].p),pi/3,"quadrature phase");
  // Check the screen-plane orientation before flipping vertical coordinates for SVG.
  const proj2=v=>[dot(v,right),dot(v,up)];
  const a=proj2(X),b=proj2(Y);eq(a[0]*b[1]-a[1]*b[0],dot(Z,camera),"xy screen orientation");
  const f=v=>(Math.abs(v)<.0005?0:v).toFixed(2);
  const esc=s=>String(s).replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");
  const tx=(x,y,t,size=14,anchor="middle",color="#18283c",bold=false)=>`<text x="${f(x)}" y="${f(y)}" font-size="${size}" text-anchor="${anchor}" fill="${color}"${bold?' font-weight="700"':''}>${esc(t)}</text>`;
  const line=(a,b,stroke,w=1,extra="")=>`<line x1="${f(a[0])}" y1="${f(a[1])}" x2="${f(b[0])}" y2="${f(b[1])}" stroke="${stroke}" stroke-width="${w}" ${extra}/>`;
  const marker=(id,color)=>`<marker id="${id}" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L7 3.5 L0 7 Z" fill="${color}"/></marker>`;
  const svg=(w,h,title,body)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" role="img" aria-label="${esc(title)}"><title>${esc(title)}</title><rect width="${w}" height="${h}" rx="12" fill="white"/><defs>${marker("axis","#66788b")}${marker("state","#2563eb")}${marker("rotation","#b45309")}</defs><g font-family="Arial, sans-serif" stroke-linecap="round" stroke-linejoin="round">${body}</g></svg>\n`;
  const circlePoints=(a,b)=>Array.from({length:97},(_,i)=>add(scale(a,Math.cos(i*pi/48)),scale(b,Math.sin(i*pi/48))));
  function sphere(cx,cy,r,v,previous=null,rotationAxis=null,t=0,projection=false){
    const p=v=>[cx+r*dot(v,right),cy-r*dot(v,up)];
    const pp=vs=>vs.map(v=>p(v).map(f).join(",")).join(" ");
    let out=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="#f8fafc" stroke="#9aabba" stroke-width="1.2"/>`;
    for(const pts of [circlePoints(X,Y),circlePoints(X,Z),circlePoints(Y,Z)]){
      let group=[pts[0]],vis=dot(pts[0],camera)>=0;
      for(let i=1;i<pts.length;i++){
        const vv=dot(pts[i],camera)>=0;
        if(vv!==vis){
          group.push(pts[i]);out+=`<polyline points="${pp(group)}" fill="none" stroke="${vis?'#b8c6d4':'#cbd5e1'}" stroke-width="1" ${vis?'':'stroke-dasharray="3 4"'}/>`;
          group=[pts[i-1],pts[i]];vis=vv;
        }else group.push(pts[i]);
      }
      out+=`<polyline points="${pp(group)}" fill="none" stroke="${vis?'#b8c6d4':'#cbd5e1'}" stroke-width="1" ${vis?'':'stroke-dasharray="3 4"'}/>`;
    }
    for(const [i,e] of [X,Y,Z].entries()){
      const name=["x","y","z"][i],ep=p(scale(e,1.15)),em=p(scale(e,-1.08));
      out+=line(em,[cx,cy],"#9aaaba",.9,'stroke-dasharray="3 4"')+line([cx,cy],ep,"#66788b",1.1,'marker-end="url(#axis)"');
      const lab=p(scale(e,1.25));
      out+=tx(lab[0],lab[1]+(i===2?-3:5),"+"+name,12,i===0?"end":i===1?"start":"middle","#40546a",true);
    }
    if(previous){
      out+=line([cx,cy],p(previous),"#8393a5",2,'stroke-dasharray="5 4"');
      const arc=Array.from({length:61},(_,i)=>rot(previous,rotationAxis,t*i/60));
      // The curve is the trajectory on the sphere, not a guessed screen-space arc.
      eq(arc[60],v,"rotation path end"); 
      out+=`<polyline points="${pp(arc)}" fill="none" stroke="#b45309" stroke-width="2.4" opacity="0.9"/>`;
      out+=line(p(arc[40]),p(arc[47]),"#b45309",2.5,'marker-end="url(#rotation)"');
    }
    if(projection){
      const zpoint=p([0,0,v[2]]);
      out+=line(p(v),zpoint,"#0f766e",1.6,'stroke-dasharray="4 4"')+line([cx,cy],zpoint,"#0f766e",2.1);
      out+=`<circle cx="${f(zpoint[0])}" cy="${f(zpoint[1])}" r="3" fill="#0f766e"/>`;
    }
    out+=line([cx,cy],p(v),"#2563eb",3.4,'marker-end="url(#state)"');
    out+=`<circle cx="${f(p(v)[0])}" cy="${f(p(v)[1])}" r="3.2" fill="#2563eb"/>`;
    return out;
  }
  const panel=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="9" fill="#fff" stroke="#d7e0ea"/>`;
  const legend=(x,y,analysis=false)=>line([x,y],[x+27,y],"#2563eb",3,'marker-end="url(#state)"')+tx(x+34,y+4,"state after step",12,"start")+line([x+164,y],[x+191,y],"#8393a5",2,'stroke-dasharray="5 4"')+tx(x+198,y+4,"state before pulse",12,"start")+line([x+350,y],[x+377,y],"#b45309",2.4,'marker-end="url(#rotation)"')+tx(x+384,y+4,"rotation path",12,"start")+(analysis?line([x+500,y],[x+527,y],"#0f766e",2,'stroke-dasharray="4 4"')+tx(x+534,y+4,"z component",12,"start"):"");
  let prep=tx(22,30,"Ramsey preparation: the same input for every analysis setting",20,"start","#18283c",true)+tx(22,51,"Fixed right-handed view from (4, 4, 3); all rotations use the same x, y, z frame.",13,"start","#526477");
  const steps=[["1  Initialize","+z = (0, 0, 1)",initial,null,null,0],["2  First pulse: Ry(+90°)","+x = (1, 0, 0)",prepared,initial,Y,pi/2],["3  Free evolution: Rz(+60°)","r = (0.500, 0.866, 0)",incoming,prepared,Z,pi/3]];
  steps.forEach((d,i)=>{let x=18+308*i;prep+=panel(x,65,292,285)+tx(x+146,89,d[0],14,"middle","#18283c",true)+sphere(x+146,210,89,d[2],d[3],d[4],d[5])+tx(x+146,331,d[1],14);});
  prep+=legend(34,378)+tx(22,406,"Educational geometry, not an experimental control waveform. Camera and state paths are computed in 3D.",12,"start","#526477");
  let analysis=tx(22,30,"Four analysis settings: identical free evolution, different second pulses",20,"start","#18283c",true)+tx(22,51,"Incoming state r = (0.500, 0.866, 0); no intermediate measurement. Same camera as preparation.",13,"start","#526477");
  for(let i=0;i<4;i++){
    const c=cases[i],x=18+462*(i%2),y=64+310*Math.floor(i/2);
    analysis+=panel(x,y,444,296)+tx(x+222,y+23,`α = ${c.a}°   |   ${c.pulse}   |   measure ${c.direction}`,15,"middle","#18283c",true);
    analysis+=sphere(x+222,y+137,88,c.result,incoming,c.axis,c.t,true);
    const coords=c.target.map(v=>Math.abs(v)<1e-12?"0":v.toFixed(3)).join(", ");
    analysis+=tx(x+222,y+249,`r′ = (${coords})  |  polar angle ${c.polar}°`,14);
    analysis+=tx(x+222,y+273,`P↑ = ${(100*c.p).toFixed(2)}%   /   P↓ = ${(100*(1-c.p)).toFixed(2)}%`,15,"middle","#0f766e",true);
  }
  analysis+=legend(32,702,true)+tx(22,730,"Dashed gray: before the second pulse. Blue: coherent state before the final z readout.",12,"start","#526477");
  const files={"02_bloch_preparation_right_hand.svg":svg(960,420,"Right-handed Bloch sphere: Ramsey preparation and free evolution",prep),"02_bloch_analysis_right_hand.svg":svg(960,744,"Right-handed Bloch sphere: four analysis pulses and probabilities",analysis)};
  return {files,checks,probabilities:cases.map(c=>({alpha:c.a,vector:c.target,p_up:c.p}))};
}

const args=process.argv.slice(2);
const check=args.includes("--check");
const i=args.indexOf("--output-dir");
if(i>=0 && !args[i+1]) throw Error("missing output directory");
const out=i>=0?args[i+1]:join(dirname(fileURLToPath(import.meta.url)),"figures");
const {files,checks,probabilities}=generate();
if(!check)mkdirSync(out,{recursive:true});
for(const [name,svg] of Object.entries(files)){
  const p=join(out,name);
  if(check){if(readFileSync(p,"utf8")!==svg)throw Error("SVG differs: "+p);}
  else writeFileSync(p,svg,"utf8");
}
console.log(JSON.stringify({checks,probabilities,figures:Object.keys(files),mode:check?"exact committed SVG check":"generation"},null,2));
