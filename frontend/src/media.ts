export type Media={id:string;name:string;mime:string;created_at:string;size:number};
export async function persistMedia(blob:Blob,name:string){const r=await fetch('/api/media?name='+encodeURIComponent(name.slice(0,200)),{method:'POST',headers:{'Content-Type':blob.type},body:blob});if(!r.ok)throw new Error('Media save failed: '+r.status);return r.json()}
export async function listMedia():Promise<Media[]>{const r=await fetch('/api/media');if(!r.ok)throw new Error('Media library unavailable');return r.json()}
export async function removeMedia(id:string){const r=await fetch('/api/media/'+encodeURIComponent(id),{method:'DELETE'});if(!r.ok)throw new Error('Delete failed')}
