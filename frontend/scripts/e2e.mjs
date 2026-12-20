import { chromium } from 'playwright';
import assert from 'node:assert/strict';
const browser = await chromium.launch({headless:true});
try {
 const page = await browser.newPage({baseURL:'http://127.0.0.1:5173'});
 const errors=[];
 page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:5173');
 const nav=page.locator('nav');
 for(const name of ['Image Studio','Motion Studio','Canvas Studio','Voice Studio','Creator Studio','Media Library','Local AI','Settings','Dashboard']){
  await nav.getByRole('button',{name}).click();
  await page.getByRole('heading',{name,level:1,exact:true}).waitFor();
 }
 const name='E2E project '+Date.now();
 await page.getByLabel('Project name').fill(name);
 await page.getByLabel('Description',{exact:true}).fill('Browser integration test');
 await page.getByRole('button',{name:'Create project',exact:true}).click();
 const tile=page.locator('article').filter({hasText:name});
 await tile.waitFor();
 await page.reload();
 await tile.waitFor();
 await tile.getByRole('button',{name:'View details'}).click();
 await page.getByRole('heading',{name,exact:true}).waitFor();
 await page.getByRole('button',{name:'Close details'}).click();
 page.once('dialog',d=>d.accept());
 await tile.getByRole('button',{name:'Delete',exact:true}).click();
 await tile.waitFor({state:'detached'});
 const before=await page.locator('.app').getAttribute('class');
 await page.getByRole('button',{name:'Toggle theme'}).click();
 const after=await page.locator('.app').getAttribute('class');
 assert.notEqual(before,after);
 await page.reload();
 assert.equal(await page.locator('.app').getAttribute('class'),after);
 const png=Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jR1sAAAAASUVORK5CYII=','base64');
 const upload=await page.request.post('/api/media?name=E2E-fixture',{headers:{'Content-Type':'image/png'},data:png});
 assert.equal(upload.status(),201);
 const asset=await upload.json();
 try {
  const download=await page.request.get('/api/media/'+asset.id);
  assert.equal(download.status(),200);
  assert.deepEqual(await download.body(),png);
 } finally {
  assert.equal((await page.request.delete('/api/media/'+asset.id)).status(),204);
 }
 assert.deepEqual(errors,[]);
 console.log('PASS: nine module navigation, project lifecycle, theme persistence, media API roundtrip');
} finally {await browser.close()}
