import { chromium } from 'playwright';
import { mkdir } from 'node:fs/promises';
const out = new URL('../../docs/screenshots/', import.meta.url);
await mkdir(out,{recursive:true});
const browser = await chromium.launch({headless:true});
try {
 const page = await browser.newPage({viewport:{width:1440,height:1000},deviceScaleFactor:1});
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:5173',{waitUntil:'networkidle'});
 const modules=['Dashboard','Image Studio','Motion Studio','Canvas Studio','Voice Studio','Creator Studio','Media Library','Local AI','Settings'];
 for(const theme of ['dark','light']){
  if(theme==='light') await page.getByRole('button',{name:'Toggle theme'}).click();
  for(const [i,name] of modules.entries()){
  await page.locator('nav').getByRole('button',{name,exact:false}).click();
  await page.getByRole('heading',{name,exact:true,level:1}).waitFor();
  await page.waitForLoadState('networkidle');
  await page.screenshot({path:new URL(String(i+1).padStart(2,'0')+'-'+name.toLowerCase().replaceAll(' ','-')+(theme==='light'?'-light':'')+'.png',out).pathname,fullPage:true,animations:'disabled'});
 }
 }
 if(errors.length)throw new Error(errors.join('\n'));
}finally{await browser.close()}
