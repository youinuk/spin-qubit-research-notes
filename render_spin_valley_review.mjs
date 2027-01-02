import fs from 'node:fs';
import path from 'node:path';
import MarkdownIt from 'markdown-it';
import {mathjax} from 'mathjax-full/js/mathjax.js';
import {TeX} from 'mathjax-full/js/input/tex.js';
import {SVG} from 'mathjax-full/js/output/svg.js';
import {liteAdaptor} from 'mathjax-full/js/adaptors/liteAdaptor.js';
import {RegisterHTMLHandler} from 'mathjax-full/js/handlers/html.js';
import {AllPackages} from 'mathjax-full/js/input/tex/AllPackages.js';
import {chromium} from 'playwright';
const adaptor=liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex=new TeX({packages:AllPackages,formatError:(_jax,error)=>{throw error;}});
const doc=mathjax.document('',{InputJax:tex,OutputJax:new SVG({fontCache:'none'})});
const md=new MarkdownIt({html:false,linkify:false});
const browser=await chromium.launch({headless:true,args:['--no-sandbox']});
const output=path.resolve('render-preview');
fs.mkdirSync(output,{recursive:true});
for(const filename of ['01_silicon_valley.md','02_spin_valley_4level.md']){
  const root=path.resolve(process.cwd(),'spin-valley/review');
  const text=fs.readFileSync(path.join(root,filename),'utf8');
  const saved=[];
  let blockCount=0,inlineCount=0;
  function equation(source,display){
    if(source.includes('throw Error('Unsupported macro in '+source);
    let result=adaptor.outerHTML(doc.convert(source.trim(),{display,em:16,ex:8,containerWidth:1100}));
    if(result.includes('data-mml-node="merror"')||result.includes('data-mjx-error'))throw Error('MathJax error '+source);
    const key='MATHRENDER'+String(saved.length).padStart(5,'0')+'END';
    if(display)blockCount++;else inlineCount++;
    saved.push({key,display,result,source});
    return display?'\n\n'+key+'\n\n':key;
  }
  const normalized=text.replace(/^```math[ \t]*\n([\s\S]*?)^```[ \t]*$/gm,(_,s)=>equation(s,true))
    .replace(/\$`([^`\n]+)`\$/g,(_,s)=>equation(s,false));
  if(/(^|[^\\])\$/.test(normalized))throw Error('Unparsed dollar delimiter');
  let html=md.render(normalized);
  for(const {key,display,result} of saved){
    if(!html.includes(key))throw Error('Missing rendered formula '+key);
    html=display?html.replace('<p>'+key+'</p>','<div class="math-block">'+result+'</div>'):html.replace(key,result);
  }
  if(html.includes('MATHRENDER'))throw Error('Unresolved math placeholder');
  // Embed the actual SVG files instead of using fake previews.
  html=html.replace(/<img src="([^"]+)" alt="([^"]*)"[^>]*>/g,(_,src,alt)=>{
    const resolved=path.resolve(root,src);
    const data=fs.readFileSync(resolved).toString('base64');
    return '<img src="data:image/svg+xml;base64,'+data+'" alt="'+alt+'">';
  });
  const page=await browser.newPage();
  const full='<!doctype html><meta charset="utf-8"><style>body{font:16px/1.65 Arial,sans-serif;margin:0;color:#202124}main{max-width:960px;margin:24px auto;padding:0 16px}h1,h2,h3{line-height:1.4}img{max-width:100%;height:auto}table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:.94em}th,td{border:1px solid #d5d9dd;padding:8px;text-align:left;overflow-wrap:anywhere}th{background:#f2f4f6}p,li,h1,h2,h3,blockquote{overflow-wrap:anywhere}.math-block{margin:14px 0;overflow-x:auto;max-width:100%}mjx-container[jax="SVG"]{display:inline-block;max-width:100%;vertical-align:middle}mjx-container[display="true"]{display:block;text-align:center}mjx-container svg{max-width:100%;height:auto}blockquote{margin:10px 0;padding:0 14px;border-left:3px solid #ddd}</style><main>'+html+'</main>';
  fs.writeFileSync(path.join(output,filename+'.html'),full);
  await page.setContent(full,{waitUntil:'load'});
  let info=await page.evaluate(()=>{
    const tables=[...document.querySelectorAll('table')].map(t=>{
      const columns=t.rows[0].cells.length;
      return {columns,rows:t.rows.length,consistent:[...t.rows].every(r=>r.cells.length===columns),mathInCells:t.querySelectorAll('mjx-container').length};
    });
    return {tables,math:document.querySelectorAll('mjx-container').length,images:[...document.images].map(i=>({ok:i.complete&&i.naturalWidth>0,alt:i.alt})),errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length};
  });
  if(info.math!==saved.length||info.errors||info.tables.some(t=>!t.consistent||t.mathInCells)||info.images.some(i=>!i.ok))throw Error(JSON.stringify(info));
  const widths=[];
  for(const width of [1050,390]){
    await page.setViewportSize({width,height:900});
    const measured=await page.evaluate(()=>{
      const main=document.querySelector('main');
      const overflow=[...document.querySelectorAll('table,.math-block')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>({kind:x.tagName,text:x.textContent.slice(0,100),w:x.scrollWidth,client:x.clientWidth}));
      return {viewport:window.innerWidth,document:document.documentElement.scrollWidth,overflow,main:main.clientWidth};
    });
    if(measured.document>width+2||measured.overflow.length)throw Error('Horizontal overflow '+JSON.stringify(measured));
    widths.push(measured);
    // Captures the first comparative table and the solution area in the actual preview.
    if(width===390){
      await page.locator('table').first().screenshot({path:path.join(output,filename+'.table.png')});
    }
  }
  console.log(JSON.stringify({filename,blockCount,inlineCount,tableCount:info.tables.length,tableColumns:info.tables.map(x=>x.columns),figures:info.images.length,widths}));
  await page.close();
}
await browser.close();
)||/\\operatorname|\\!/.test(source))throw Error('Unsupported macro in '+source);
    let result=adaptor.outerHTML(doc.convert(source.trim(),{display,em:16,ex:8,containerWidth:1100}));
    if(result.includes('data-mml-node="merror"')||result.includes('data-mjx-error'))throw Error('MathJax error '+source);
    const key='MATHRENDER'+String(saved.length).padStart(5,'0')+'END';
    if(display)blockCount++;else inlineCount++;
    saved.push({key,display,result,source});
    return display?'\n\n'+key+'\n\n':key;
  }
  const normalized=text.replace(/^```math[ \t]*\n([\s\S]*?)^```[ \t]*$/gm,(_,s)=>equation(s,true))
    .replace(/\$`([^`\n]+)`\$/g,(_,s)=>equation(s,false));
  if(/(^|[^\\])\$/.test(normalized))throw Error('Unparsed dollar delimiter');
  let html=md.render(normalized);
  for(const {key,display,result} of saved){
    if(!html.includes(key))throw Error('Missing rendered formula '+key);
    html=display?html.replace('<p>'+key+'</p>','<div class="math-block">'+result+'</div>'):html.replace(key,result);
  }
  if(html.includes('MATHRENDER'))throw Error('Unresolved math placeholder');
  // Embed the actual SVG files instead of using fake previews.
  html=html.replace(/<img src="([^"]+)" alt="([^"]*)"[^>]*>/g,(_,src,alt)=>{
    const resolved=path.resolve(root,src);
    const data=fs.readFileSync(resolved).toString('base64');
    return '<img src="data:image/svg+xml;base64,'+data+'" alt="'+alt+'">';
  });
  const page=await browser.newPage();
  const full='<!doctype html><meta charset="utf-8"><style>body{font:16px/1.65 Arial,sans-serif;margin:0;color:#202124}main{max-width:960px;margin:24px auto;padding:0 16px}h1,h2,h3{line-height:1.4}img{max-width:100%;height:auto}table{width:100%;border-collapse:collapse;table-layout:fixed;font-size:.94em}th,td{border:1px solid #d5d9dd;padding:8px;text-align:left;overflow-wrap:anywhere}th{background:#f2f4f6}p,li,h1,h2,h3,blockquote{overflow-wrap:anywhere}.math-block{margin:14px 0;overflow-x:auto;max-width:100%}mjx-container[jax="SVG"]{display:inline-block;max-width:100%;vertical-align:middle}mjx-container[display="true"]{display:block;text-align:center}mjx-container svg{max-width:100%;height:auto}blockquote{margin:10px 0;padding:0 14px;border-left:3px solid #ddd}</style><main>'+html+'</main>';
  fs.writeFileSync(path.join(output,filename+'.html'),full);
  await page.setContent(full,{waitUntil:'load'});
  let info=await page.evaluate(()=>{
    const tables=[...document.querySelectorAll('table')].map(t=>{
      const columns=t.rows[0].cells.length;
      return {columns,rows:t.rows.length,consistent:[...t.rows].every(r=>r.cells.length===columns),mathInCells:t.querySelectorAll('mjx-container').length};
    });
    return {tables,math:document.querySelectorAll('mjx-container').length,images:[...document.images].map(i=>({ok:i.complete&&i.naturalWidth>0,alt:i.alt})),errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length};
  });
  if(info.math!==saved.length||info.errors||info.tables.some(t=>!t.consistent||t.mathInCells)||info.images.some(i=>!i.ok))throw Error(JSON.stringify(info));
  const widths=[];
  for(const width of [1050,390]){
    await page.setViewportSize({width,height:900});
    const measured=await page.evaluate(()=>{
      const main=document.querySelector('main');
      const overflow=[...document.querySelectorAll('table,.math-block')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>({kind:x.tagName,text:x.textContent.slice(0,100),w:x.scrollWidth,client:x.clientWidth}));
      return {viewport:window.innerWidth,document:document.documentElement.scrollWidth,overflow,main:main.clientWidth};
    });
    if(measured.document>width+2||measured.overflow.length)throw Error('Horizontal overflow '+JSON.stringify(measured));
    widths.push(measured);
    // Captures the first comparative table and the solution area in the actual preview.
    if(width===390){
      await page.locator('table').first().screenshot({path:path.join(output,filename+'.table.png')});
    }
  }
  console.log(JSON.stringify({filename,blockCount,inlineCount,tableCount:info.tables.length,tableColumns:info.tables.map(x=>x.columns),figures:info.images.length,widths}));
  await page.close();
}
await browser.close();
