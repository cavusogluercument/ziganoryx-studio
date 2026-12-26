import React,{useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
import ImageStudio from './ImageStudio';
import MediaLibrary from './MediaLibrary';
import MotionStudio from './MotionStudio';
import CanvasStudio from './CanvasStudio';
import VoiceStudio from './VoiceStudio';
import CreatorStudio from './CreatorStudio';
import LocalAI from './LocalAI';
import Settings from './Settings';
import Projects from './Projects';
import History from './History';
import Analytics from './Analytics';
const modules = ['Dashboard','Image Studio','Motion Studio','Canvas Studio','Voice Studio','Creator Studio','Media Library','Local AI','Settings'];
const icons=['◈','▧','▷','✎','♫','✦','▤','⌘','⚙'];
const descriptions = ['Your creative workspace','Create images from prompts','Explore video workflows','Edit and refine images','Explore speech and audio','Plan your next content','Organize creative assets','Configure local inference','Manage provider preferences'];
function App(){
 const [active,setActive]=useState(0); const [prompt,setPrompt]=useState(''); const [light,setLight]=useState(()=>{try{return localStorage.getItem('ziganoryx.theme')==='light'}catch{return false}}); const changeTheme=(value:boolean)=>{setLight(value);try{localStorage.setItem('ziganoryx.theme',value?'light':'dark')}catch{}};
 return <div className={light?'app light':'app'}><a className="skip-link" href="#workspace">Skip to workspace</a><aside><h2 className="brand-heading"><img src="/brand.svg" alt="" width="36" height="36"/> ZIGANORYX</h2><small>CREATIVE STUDIO</small><nav aria-label="Studio modules">{modules.map((m,i)=><button key={m} aria-current={active===i?"page":undefined} className={active===i?'selected':''} onClick={()=>{setActive(i);setPrompt('')}}><span aria-hidden="true">{icons[i]}</span>{m}</button>)}</nav><small>v0.1.0 · Alpha</small></aside><main id="workspace"><header><span>WORKSPACE / {modules[active]}</span><button className="theme-toggle" aria-pressed={light} onClick={()=>changeTheme(!light)}>Toggle theme</button></header><h1>{modules[active]}</h1><p>{descriptions[active]}</p>{active===0?<><section className="hero"><small>YOUR CREATIVE WORKSPACE</small><h2>Beyond the Peaks of Imagination.</h2><p>Explore image, motion, voice and local AI workflows in one studio.</p><button onClick={()=>setActive(1)}>Open Image Studio</button></section><section className="grid">{modules.slice(1).map((m,i)=><button className="tile" key={m} onClick={()=>setActive(i+1)}><span className="module-icon" aria-hidden="true">{icons[i+1]}</span><strong>{m}</strong><p>{descriptions[i+1]}</p></button>)}</section><Projects/><Analytics/><History/></>:<section className="panel"><span className="status">ALPHA · Creative workspace</span>{active===8?<Settings light={light} onTheme={changeTheme}/>:active===7?<LocalAI/>:active===5?<CreatorStudio/>:active===4?<VoiceStudio/>:active===3?<CanvasStudio/>:active===2?<MotionStudio/>:active===6?<MediaLibrary/>:active===1?<ImageStudio/>:active<6?<><h2>Creative input</h2><textarea value={prompt} onChange={e=>setPrompt(e.target.value)} placeholder="Describe your creative idea"/><button disabled>Generate — provider not connected</button></>:<p>{active===6?'No assets yet.':active===7?'Local inference is not configured.':'Provider configuration is not implemented yet.'}</p>}</section>}</main></div>
}
createRoot(document.getElementById('root')!).render(<App/>);