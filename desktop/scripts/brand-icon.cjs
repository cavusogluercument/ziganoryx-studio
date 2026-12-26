const sharp = require('sharp');
const fs = require('node:fs/promises');
const path = require('node:path');
async function main(){
 const root=path.resolve(__dirname,'..');
 const source=path.join(root,'../frontend/public/brand.svg');
 const sizes=[16,32,48,64,128,256];
 const images=await Promise.all(sizes.map(size=>sharp(source).resize(size,size).png().toBuffer()));
 const header=Buffer.alloc(6+16*sizes.length);
 header.writeUInt16LE(1,2);header.writeUInt16LE(sizes.length,4);
 let offset=header.length;
 sizes.forEach((size,i)=>{
  const pos=6+i*16;
  header[pos]=header[pos+1]=size===256?0:size;
  header.writeUInt16LE(1,pos+4);header.writeUInt16LE(32,pos+6);
  header.writeUInt32LE(images[i].length,pos+8);header.writeUInt32LE(offset,pos+12);
  offset+=images[i].length;
 });
 await fs.mkdir(path.join(root,'build'),{recursive:true});
 await fs.writeFile(path.join(root,'build/icon.ico'),Buffer.concat([header,...images]));
 console.log('Generated multi-resolution Windows ICO');
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
