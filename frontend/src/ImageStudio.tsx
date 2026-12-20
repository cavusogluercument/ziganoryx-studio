import {useState} from 'react';
import {saveAsset} from './library';
export default function ImageStudio(){
 const [engine,setEngine]=useState('cloud');const [prompt,setPrompt]=useState(''); const [size,setSize]=useState('1024x1024'); const [busy,setBusy]=useState(false); const [error,setError]=useState(''); const [image,setImage]=useState('');
 async function generate(){
  setBusy(true);setError('');setImage('');
  try {
   const res=await fetch(engine==='local'?'/api/local/images/generate':'/api/images/generate',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({prompt,size})});
   const data=await res.json();
   if(!res.ok) throw new Error(typeof data.detail==='string'?data.detail:'Request failed');
   const encoded=data.data?.[0]?.b64_json;
   if(typeof encoded!=='string') throw new Error('No image returned');
   const url='data:image/png;base64,'+encoded; setImage(url); try {saveAsset({id:crypto.randomUUID(),prompt,image:url,createdAt:new Date().toISOString()})} catch {setError('Image generated, but browser storage is full or unavailable. Download it manually.')}
  } catch(e){setError(e instanceof Error?e.message:'Generation failed')} finally{setBusy(false)}
 }
 return <div><h2>Generate an image</h2><label>Engine <select value={engine} onChange={e=>setEngine(e.target.value)}><option value="cloud">OpenAI</option><option value="local">ComfyUI (SDXL-compatible checkpoint)</option></select></label><label>Prompt<textarea value={prompt} maxLength={4000} onChange={e=>setPrompt(e.target.value)}/></label><label>Resolution <select value={size} onChange={e=>setSize(e.target.value)}><option>1024x1024</option><option>1536x1024</option><option>1024x1536</option></select></label><button disabled={busy||!prompt.trim()} onClick={generate}>{busy?'Generating…':'Generate image (cloud may incur API charges)'}</button>{error&&<p role="alert">{error}</p>}{image&&<figure><img src={image} alt="Generated artwork" style={{maxWidth:'100%'}}/><figcaption><a href={image} download="ziganoryx-image.png">Download PNG</a></figcaption></figure>}</div>
}