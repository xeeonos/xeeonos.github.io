from drv import *
import json
C="Main.panel.statusArea.dateMenu._clockDisplay"
txt=ev(C+".text"); FIX=f"{C}.text={json.dumps(txt)};"
ws(0); ev("global.get_window_actors().map(a=>a.meta_window).filter(w=>w.get_window_type()==0).forEach(w=>w.delete(0)); Main.messageTray.getSources().forEach(s=>s.destroy())"); time.sleep(1)
spawn("nautilus -w /home/alex/Pictures"); time.sleep(4)
spawn("gnome-text-editor '/home/alex/Documents/Weekend in Lisbon.md'"); time.sleep(3)
for _ in range(2):
    place('Nautilus',130,70,720,540); place('TextEditor',700,130,530,530); time.sleep(1)
# desktop stills
for m,s in (('d','prefer-dark'),('l','default')):
    spawn("gsettings set org.gnome.desktop.interface color-scheme "+s); time.sleep(3.5); ev(FIX); shot('desk-'+m)
# window grows, the Dock steps aside
w('Nautilus',"w.activate(global.get_current_time())"); time.sleep(1); ev(FIX); shot('mx_start')
F=45; ev(f"imports.gi.St.Settings.get().slow_down_factor={F}")
log=[]
for ph,js in (('a','w.maximize()'),('b','w.unmaximize()')):
    w('Nautilus',js); t0=time.time(); i=0
    while time.time()-t0<F*.42:
        a=time.time(); ev(FIX); shot(f'mx{ph}{i:02d}'); log.append((ph,i,((a+time.time())/2-t0)/F)); i+=1
    time.sleep(2)
ev("imports.gi.St.Settings.get().slow_down_factor=1"); time.sleep(1.5); ev(FIX); shot('mx_end')
open('/tmp/mx.json','w').write(json.dumps(log))
# gestures
w('TextEditor',"w.change_workspace_by_index(1,true)"); time.sleep(.5); w('TextEditor',"w.move_resize_frame(true,370,90,540,560)")
w('Nautilus',"w.activate(global.get_current_time())"); time.sleep(.5); maxi('Nautilus'); time.sleep(2)
N=96
def rec(T,p):
    ev(f"{T}.emit('begin',0)")
    for i in range(N+1):
        ev(f"{T}.emit('update',{i/N});{FIX}"); time.sleep(.05); shot(f'{p}{i:03d}')
rec('Main.overview._swipeTracker','ov'); ev("Main.overview._swipeTracker.emit('end',150,0)"); time.sleep(1.5)
rec('Main.wm._workspaceAnimation._swipeTracker','ws'); ev("Main.wm._workspaceAnimation._swipeTracker.emit('end',150,1)")
print('done')
