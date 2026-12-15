import fs from 'node:fs';
import path from 'node:path';
import katex from 'katex';
import {marked} from 'marked';
import {fileURLToPath} from 'node:url';
import {gzipSync} from 'node:zlib';
import {dir,groups,data,rev,orig,build,downloads,byfile} from './source.mjs';
const enc=txt=>gzipSync(Buffer.from(txt),{level:5}).toString('base64');
const escape=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
let stats={n:0,m:0,bad:0,files:0,href:0,broken:0,external:0,bsize:0}, errors=[];
function render(item){
 const maths=[];
 const tex=(source,displayMode)=>{
   ++stats.n;
   let x=source.trim().replace(/\n\s*\n/g,'\n').replace(/\\(?:label|eqref)\{[^{}]*\}/g,'');
   if(x==="&")x="\\&";
   let r;
   try{
     r=katex.renderToString(x,{displayMode,throwOnError:true,output:'htmlAndMathml',strict:'ignore',trust:false,macros:{'\\mathbf1':'\\mathbf{1}'}})
   }catch(e){
     ++stats.bad;
     errors.push([item.id,'math',String(e).slice(0,145),x.slice(0,96)]);
     r='<code class="raw-math">'+escape(source)+'</code>';
   }
   const token='KATEXREF'+maths.length+'XX';
   maths.push(displayMode?'<div class="math-block">'+r+'</div>':r);
   return token;
 };
 const blk=(_,x)=>'\n\n'+tex(x,true)+'\n\n';
 const inl=(_,x)=>tex(x,false);
 let input=item.src.replace(/^## /,'# ').replace(/^\uFEFF/,'');
 const code=[];
 input=input.replace(/^(?:```|~~~).*?[\s\S]*?^(?:```|~~~)[ \t]*(?=\n|$)|`[^`\n]+`/gm,x=>{
  const k=code.push(x)-1;return 'SOURCEFRAG'+k+'X';
 });
 input=input.replace(/\$\$([\s\S]*?)\$\$/g,blk).replace(/\\\[([\s\S]*?)\\\]/g,blk)
    .replace(/\\\(([\s\S]*?)\\\)/g,inl).replace(/(?<!\\)\$([^$]+?)\$/g,inl)
    .replace(/SOURCEFRAG(\d+)X/g,(_,k)=>code[k]);
 let html=marked.parse(input,{gfm:true,renderer:undefined});
 html=html.replace(/href="([^"]*)"/g,(_,url)=>{
  if(/^https?:\/\//.test(url)){stats.external++;return 'target="_blank" rel="noopener noreferrer" href="'+url+'"'}
  let [p,anchor]=url.split('#'), loc=p?path.posix.join(path.posix.dirname(item.file),decodeURIComponent(p)):item.file;
  let target=byfile[loc]||byfile[loc.replace(/\/$/,'')+'/README.md'];
  if(!target){
   errors.push([item.id,'link',url,loc]);stats.broken++;return 'data-path="'+url+'"';
  }
  ++stats.href;
  return 'href="#'+target.id+(anchor?'@'+anchor:'')+'"';
 });
 html=html.replace(/<p>KATEXREF(\d+)XX<\/p>/g,(m,k)=>maths[k]?.startsWith('<div')?'KATEXREF'+k+'XX':m)
  .replace(/KATEXREF(\d+)XX/g,(_,k)=>{stats.m++;return maths[+k]})
  .replace(/<table>/g,'<div class="table-outer"><table>').replace(/<\/table>/g,'</table></div>');
 const leftovers=input.replace(/^```.*?[\s\S]*?^```/gm,'').split('\n').filter(t=>/(?:^|[^\\])\$\S|\\\(|KATEXREF\d+XXKATEXREF/.test(t));
 if(leftovers.length)errors.push([item.id,'delimiters',leftovers.length,leftovers[0].slice(0,110)]);
 if(/<script\b|<iframe\b|<img\b|<style\b|<object\b|<embed\b|\bon\w+="[^"]+"/i.test(html)) errors.push([item.id,'html','inspect']);
 stats.files++;
 return html;
}
const packing=process.argv.includes('--pack');
let packets={},indices=[],toc={};
for(const it of data){
 let {src,md,bin,id,group,h,name,file}=it;
 let out=md?render(it):src;
 let bytes=enc(out);
 if(packing)packets[id]=bytes;
 stats.bsize+=bytes.length;
 indices.push({id,group,h,name,file,md,bin});
}
console.log(stats);
if(errors.length || stats.n !== stats.m){
 console.error(errors.slice(0,20));
 throw Error('Unresolved links, markup or formulas');
}
if(packing){
 const dist=path.dirname(fileURLToPath(import.meta.resolve('katex')));
 const css=fs.readFileSync(path.join(dist,'katex.min.css'),'utf8').replace(/@font-face\{([^}]+)\}/g,(s,inner)=>{
   const url=s.match(/url\(["']?([^)"']+\.woff2)["']?\)/)?.[1];
   if(!url) throw Error('Missing math font: '+inner);
   return '@font-face{'+inner.split('src:')[0]+'src:url(data:font/woff2;base64,'+fs.readFileSync(path.join(dist,url)).toString('base64')+') format("woff2");font-display:swap}';
 });
 const read=f=>fs.readFileSync(path.join(build,f),'utf8');
 const licenses=[fs.readFileSync(path.join(dir,'LICENSE'),'utf8'),read('katex-license.txt'),read('ofl.txt'),read('marked-license.txt')];
 const payload=JSON.stringify({rev,orig,groups,indices,packets,licenses}).replaceAll('<','\\u003c');
 const page=read('template.html').replace('/*MATH*/',()=>css).replace('/*STYLE*/',()=>read('reader.css')).replace('/*LIBRARY*/',()=>payload).replace('/*VIEWS*/',()=>read('views.js'));
 fs.mkdirSync(downloads,{recursive:true});
 fs.writeFileSync(path.join(downloads,'Atlas.html'),page);
}
