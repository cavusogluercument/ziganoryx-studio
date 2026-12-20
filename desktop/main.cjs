const {app, BrowserWindow, dialog, session} = require('electron');
const origin = 'http://127.0.0.1:8000';
let win;
async function openStudio(){
  try {
    const response = await fetch(origin + '/api/health', {signal: AbortSignal.timeout(3000)});
    if (!response.ok || (await response.json()).status !== 'ok') throw new Error('Not ready');
  } catch {
    dialog.showErrorBox('Ziganoryx Studio', 'Start the local Docker Compose studio first, then reopen the desktop app.');
    app.quit();
    return;
  }
  session.defaultSession.setPermissionRequestHandler((_contents,_permission,callback)=>callback(false));
  session.defaultSession.setPermissionCheckHandler(()=>false);
  win = new BrowserWindow({width:1440,height:960,minWidth:800,minHeight:600,title:'Ziganoryx Studio',backgroundColor:'#101820',webPreferences:{nodeIntegration:false,contextIsolation:true,sandbox:true,webSecurity:true}});
  win.webContents.setWindowOpenHandler(()=>({action:'deny'}));
  win.webContents.on('will-navigate',(event,url)=>{
    try {if(new URL(url).origin!==origin) event.preventDefault()} catch {event.preventDefault()}
  });
  win.webContents.on('will-redirect',(event,url)=>{
    try {if(new URL(url).origin!==origin) event.preventDefault()} catch {event.preventDefault()}
  });
  await win.loadURL(origin);
}
app.whenReady().then(openStudio).catch(()=>{dialog.showErrorBox('Ziganoryx Studio','Unable to open the local workspace.');app.quit()});
app.on('window-all-closed',()=>app.quit());
