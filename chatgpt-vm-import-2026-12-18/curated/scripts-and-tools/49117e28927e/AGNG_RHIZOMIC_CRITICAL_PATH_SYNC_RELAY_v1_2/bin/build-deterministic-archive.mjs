#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import zlib from "node:zlib";
import { spawnSync } from "node:child_process";
import { sha256 } from "./common.mjs";

const BLOCK=512;
const octal=(value,length)=>`${value.toString(8).padStart(length-1,"0")}\0`;
const put=(buffer,offset,length,value)=>{ const bytes=Buffer.from(value); if (bytes.length>length) throw new Error(`tar field overflow: ${value}`); bytes.copy(buffer,offset); };
const splitName=(name)=>{ if (Buffer.byteLength(name)<=100) return {name,prefix:""}; for (let i=name.lastIndexOf("/");i>0;i=name.lastIndexOf("/",i-1)) { const prefix=name.slice(0,i); const base=name.slice(i+1); if (Buffer.byteLength(prefix)<=155&&Buffer.byteLength(base)<=100) return {name:base,prefix}; } throw new Error(`ustar path too long: ${name}`); };
const header=(member,size,type)=>{ const h=Buffer.alloc(BLOCK); const names=splitName(member); put(h,0,100,names.name); put(h,100,8,octal(type==="5"?0o755:0o644,8)); put(h,108,8,octal(0,8)); put(h,116,8,octal(0,8)); put(h,124,12,octal(size,12)); put(h,136,12,octal(0,12)); h.fill(0x20,148,156); put(h,156,1,type); put(h,257,6,"ustar\0"); put(h,263,2,"00"); put(h,345,155,names.prefix); const sum=h.reduce((n,b)=>n+b,0); put(h,148,8,`${sum.toString(8).padStart(6,"0")}\0 `); return h; };
const pad=(n)=>Buffer.alloc((BLOCK-(n%BLOCK))%BLOCK);
const walk=(root,base,dir=root)=>{ const rel=path.relative(root,dir).split(path.sep).join("/"); const entries=[]; if (dir===root) entries.push({member:`${base}/`,file:dir,type:"5"}); else entries.push({member:`${base}/${rel}/`,file:dir,type:"5"}); for (const e of fs.readdirSync(dir,{withFileTypes:true})) { const p=path.join(dir,e.name); if (e.isSymbolicLink()) throw new Error(`symlink forbidden: ${p}`); if (e.isDirectory()) entries.push(...walk(root,base,p)); else if (e.isFile()) entries.push({member:`${base}/${path.relative(root,p).split(path.sep).join("/")}`,file:p,type:"0"}); else throw new Error(`special file forbidden: ${p}`); } return entries; };

try {
  const rootIndex=process.argv.indexOf("--package-root"); const outIndex=process.argv.indexOf("--output"); const root=path.resolve(rootIndex>=0?process.argv[rootIndex+1]:path.resolve(path.dirname(new URL(import.meta.url).pathname),"..")); const output=path.resolve(outIndex>=0?process.argv[outIndex+1]:path.join(path.dirname(root),`${path.basename(root)}.tar.gz`)); const verification=spawnSync(process.execPath,[path.join(root,"bin/verify-package.mjs"),"--package-root",root],{encoding:"utf8"}); if(verification.status!==0) throw new Error(`package verification failed before archive\n${verification.stdout}\n${verification.stderr}`); const members=walk(root,path.basename(root)).sort((a,b)=>a.member<b.member?-1:a.member>b.member?1:0); const chunks=[];
  for (const item of members) { const bytes=item.type==="0"?fs.readFileSync(item.file):Buffer.alloc(0); chunks.push(header(item.member,bytes.length,item.type)); if (bytes.length) chunks.push(bytes,pad(bytes.length)); }
  chunks.push(Buffer.alloc(BLOCK*2)); const tar=Buffer.concat(chunks); const gzip=zlib.gzipSync(tar,{level:9,mtime:0}); gzip.fill(0,4,8); gzip[9]=255; fs.writeFileSync(output,gzip,{mode:0o644}); const digest=sha256(gzip); fs.writeFileSync(`${output}.sha256`,`${digest}  ${path.basename(output)}\n`,{mode:0o644}); process.stdout.write(`${JSON.stringify({status:"DETERMINISTIC_ARCHIVE_BUILT",path:output,sha256:digest,byteCount:gzip.length,memberCount:members.length,tarFormat:"USTAR",mtime:0,uid:0,gid:0,fileMode:"0644",directoryMode:"0755",gzipLevel:9,gzipHeaderOs:255},null,2)}\n`);
} catch(e) { process.stderr.write(`${e.stack||e.message}\n`); process.exit(1); }
