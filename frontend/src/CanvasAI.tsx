import {useState} from 'react';
import {persistMedia} from './media';
export default function CanvasAI({source}:{source:()=>HTMLCanvasElement|null}){
 const [mode,setMode]=useState('inpaint'),[prompt,setPrompt]=useState(''),[busy,setBusy]=useState(false),[status,setStatus]=useState(''),[result,setResult]=useState('');
 const [x,setX]=useState(25),[y,setY]=useState(25),[w,setW]=useState(50),[h,setH]=useState(50);
 async function run(){const original=source();if(!original||!prompt.trim())return;setBusy(true);setStatus('Generating…');setResult('');try{
 const image=document.createElement('canvas'),mask=document.createElement('canvas');image.width=mask.width=1024;image.height=mask.height=1024;
 const ctx=image.getContext('2d')!,mc=mask.getContext('2d')!;mc.fillStyle='white';mc.fillRect(0,0,1024,1024);
 const area=mode==='outpaint'?768:1024;const fit=Math.min(area/original.width,area/original.height);const iw=original.width*fit,ih=original.height*fit;const ix=(1024-iw)/2,iy=(1024-ih)/2;ctx.drawImage(original,ix,iy,iw,ih);
 if(mode==='outpaint'){mc.clearRect(0,0,1024,1024);mc.fillRect(ix,iy,iw,ih)}else{mc.clearRect(x*10.24,y*10.24,w*10.24,h*10.24)}
 const r=await fetch('/api/canvas/ai-edit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt,image:image.toDataURL('image/png').split(',')[1],mask:mask.toDataURL('image/png').split(',')[1]})});if(!r.ok)throw new Error('AI edit failed: '+r.status);const data=await r.json();const url='data:image/png;base64,'+data.data[0].b64_json;setResult(url);try{await persistMedia(await(await fetch(url)).blob(),'AI '+mode);setStatus('Saved to Media Library')}catch{setStatus('Result ready; library save failed')}
 }catch(e){setStatus(String(e))}finally{setBusy(false)}}
 return <section><h3>AI image editing</h3><p>Cloud processing sends your image and prompt to OpenAI and may incur charges. Output is square.</p><select value={mode} onChange={e=>setMode(e.target.value)}><option value="inpaint">Inpainting</option><option value="outpaint">Outpainting</option></select>{mode==='inpaint'&&<div className="grid">{([['X',x,setX],['Y',y,setY],['Width',w,setW],['Height',h,setH]] as const).map(([label,value,set])=><label key={label}>{label} {value}%<input type="range" min="0" max="100" value={value} onChange={e=>set(Number(e.target.value))}/></label>)}</div>}<textarea value={prompt} maxLength={4000} onChange={e=>setPrompt(e.target.value)} placeholder="Describe the desired edit"/><button disabled={busy||!prompt.trim()} onClick={run}>Generate AI edit</button><p role="status">{status}</p>{result&&<><img src={result} alt="AI edit result" style={{maxWidth:'100%'}}/><a href={result} download="ziganoryx-ai-edit.png">Download PNG</a></>}</section>
}
