export type Asset={id:string;prompt:string;image:string;createdAt:string};
const key='ziganoryx.assets.v1';
export function listAssets():Asset[]{try{const data=JSON.parse(localStorage.getItem(key)||'[]');return Array.isArray(data)?data:[]}catch{return []}}
export function saveAsset(asset:Asset){localStorage.setItem(key,JSON.stringify([asset,...listAssets()].slice(0,20)))}
export function deleteAsset(id:string){localStorage.setItem(key,JSON.stringify(listAssets().filter(a=>a.id!==id)))}
