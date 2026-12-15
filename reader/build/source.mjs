import fs from 'node:fs';
import path from 'node:path';
import cp from 'node:child_process';
export const dir=cp.execFileSync('git',['rev-parse','--show-toplevel'],{encoding:'utf8'}).trim();
export const build=path.join(dir,'reader','build');
export const downloads=path.join(dir,'reader','downloads');
const catalog=JSON.parse(cp.execFileSync('python3',['-IB',path.join(build,'package.py'),'--list'],{cwd:dir,encoding:'utf8'}));
export const rev=catalog.revision.slice(0,10);
export const orig=catalog.start.slice(0,10);
const base=stem=>'experiments/codex-'+stem+'-20261214/';
const cert=stem=>'certificates/erdos-'+stem+'/';
export const groups=[
 ['guide','The expedition','Start here','reader/'],
 ['699','Binomial coefficients','Cubic exceptions',base('699-surfaces')],
 ['699a','The original reduction','Fifth-root search',base('699-cubic')],
 ['699b','Interpolation','Earlier determinants',base('699-determinants')],
 ['699c','Algebraic restrictions','Norms',base('699-norms')],
 ['104','Unit circles','Ten and eleven points',cert('104-ten')],
 ['502','Two distances','Equality and packings',base('502-equality')],
 ['sokal','The deformed exponential','Zeros and graph laws',base('906-zeros')+'sokal/'],
 ['906','Derivative zeros','Gaps and coverings',base('906-zeros')],
 ['276','Fibonacci-like sequences','Finite covers',base('276-covers')],
 ['1100','Coprime divisors','Adjacent pairs and runs',base('1100-shift')],
 ['1041','Lemniscate paths','Lengths and detours',base('1041-paths')],
 ['509','Disk covers','Logarithmic capacity',base('509-capacity')],
 ['1060','Inverse divisor sums','Fibers and exponents',base('1060-fibers')],
 ['1060a','Exact minima','Finite certificates',cert('1060-minima')],
 ['552','Stars and cycles','Ramsey numbers',base('552-cycles')],
 ['243','Reciprocal tails','Sylvester recurrence',base('243-tails')],
 ['153','Sidon sumsets','Correlations',base('153-sidon')],
 ['835','Johnson colorings','Symmetry obstructions',base('835-symmetry')],
 ['962','The plateau','Baseline certificate',cert('962-plateau')],
 ['ref552','Ramsey witness','Prior certificate',cert('552-f39')],
 ['ref962','Plateau checker','Prior source',cert('962')]
];
const names=catalog.files;
export const data=names.map(file=>{
 const [group,label,nick,root]=groups.find(g=>file.startsWith(g[3]));
 const name=file.slice(root.length),md=name.endsWith('.md');
 const id=(group+'/'+name).replace(/\/README\.md$/,'').replace(/\.md$/,'').toLowerCase();
 const bin=file.endsWith('.gz');
 const src=bin?'':fs.readFileSync(path.join(dir,file),'utf-8');
 let h=md?src.match(/^#{1,2}\s+(.+)/m)?.[1]:name;
 return {id,group,file,name,label,nick,md,src,bin,h:h||name};
});
export const byid=Object.fromEntries(data.map(v=>[v.id,v]));
export const byfile=Object.fromEntries(data.map(v=>[v.file,v]));
if(new Set(data.map(i=>i.id)).size!==data.length)throw Error('duplicate ID');
export const specials=['1041/distance.html.in'];
