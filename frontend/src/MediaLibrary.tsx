import {useEffect,useState} from 'react';
import {listAssets,deleteAsset} from './library';
import {listMedia,removeMedia,type Media} from './media';
export default function MediaLibrary(){
 const [assets,setAssets]=useState(listAssets);const [media,setMedia]=useState<Media[]>([]);const [query,setQuery]=useState('');const [error,setError]=useState('');const [busy,setBusy]=useState(false);
 async function refresh(){setBusy(true);setError('');try{setMedia(await listMedia())}catch(e){setError(String(e))}finally{setBusy(false)}}
 useEffect(()=>{void refresh()},[]);
 async function remove(id:string){if(!window.confirm('Delete saved media?'))return;try{await removeMedia(id);setMedia(old=>old.filter(m=>m.id!==id))}catch(e){setError(String(e))}}
 return <section><h2>Persistent media</h2><input aria-label="Search assets" placeholder="Search media" value={query} onChange={e=>setQuery(e.target.value)}/><button disabled={busy} onClick={refresh}>Refresh</button>{error&&<p role="alert">{error}</p>}<div className="grid">{media.filter(m=>m.name.toLowerCase().includes(query.toLowerCase())).map(m=><article className="tile" key={m.id}><strong>{m.name}</strong><p>{m.mime} · {Math.ceil(m.size/1024)} KiB</p><small>{new Date(m.created_at).toLocaleString()}</small><p><a href={'/api/media/'+m.id} download={m.id+(m.mime==='audio/mpeg'?'.mp3':m.mime==='image/jpeg'?'.jpg':'.png')}>Download</a></p><button onClick={()=>remove(m.id)}>Delete</button></article>)}</div>{!busy&&!error&&!media.length&&<p>No persistent media yet.</p>}<h2>Legacy browser images</h2><div className="grid">{assets.filter(a=>a.prompt.toLowerCase().includes(query.toLowerCase())).map(a=><article className="tile" key={a.id}><img src={a.image} alt={a.prompt} style={{width:'100%'}}/><p>{a.prompt}</p><a href={a.image} download={a.id+'.png'}>Download</a><button onClick={()=>{if(window.confirm('Delete browser image?')){deleteAsset(a.id);setAssets(listAssets())}}}>Delete</button></article>)}</div></section>
}
