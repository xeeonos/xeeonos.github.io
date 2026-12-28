import gi,time,shutil,os,json
gi.require_version('Gio','2.0')
from gi.repository import Gio,GLib
bus=Gio.bus_get_sync(Gio.BusType.SESSION)
SH='org.gnome.Shell'
def ev(js):
    r=bus.call_sync(SH,'/org/gnome/Shell',SH,'Eval',GLib.Variant('(s)',(js,)),None,0,60000,None).unpack()
    if not r[0]: raise Exception(r[1]+' <- '+js[:100])
    return json.loads(r[1]) if r[1] else None
O='/home/alex/.cache/shots'; os.makedirs(O,exist_ok=True)
def shot(n,cursor=False):
    bus.call_sync(SH,'/org/gnome/Shell/Screenshot',SH+'.Screenshot','Screenshot',GLib.Variant('(bbs)',(cursor,False,f'{O}/{n}.png')),None,0,60000,None)
def launch(app,args=''):
    ev(f"imports.gi.Shell.AppSystem.get_default().lookup_app('{app}').activate()")
def wins():
    return ev("global.get_window_actors().map(a=>a.meta_window).filter(w=>w.get_window_type()==0).map(w=>[w.get_title(),w.get_gtk_application_id()||w.get_wm_class(),w.get_workspace().index()])")
def w(sel,js):
    "js uses w"
    return ev("(()=>{const w=global.get_window_actors().map(a=>a.meta_window).find(w=>((w.get_gtk_application_id()||'')+' '+w.get_wm_class()+' '+w.get_title()).includes('%s')); if(!w) return 'none'; %s; return 'ok'})()"%(sel,js))
def place(sel,x,y,W,H): 
    return w(sel,f"w.unmaximize(); w.move_resize_frame(true,{x},{y},{W},{H})")
def maxi(sel): return w(sel,"w.maximize()")
def ws(i): ev(f"global.workspace_manager.get_workspace_by_index({i}).activate(global.get_current_time())")
def spawn(cmd): ev("imports.gi.GLib.spawn_command_line_async(%s)"%json.dumps(cmd))
def key(*codes):
    ks=','.join(map(str,codes))
    ev(f"(()=>{{globalThis._k??=imports.gi.Clutter.get_default_backend().get_default_seat().create_virtual_device(imports.gi.Clutter.InputDeviceType.KEYBOARD_DEVICE);const t=imports.gi.GLib.get_monotonic_time();const k=[{ks}];k.forEach(c=>_k.notify_keyval(t,c,1));k.reverse().forEach(c=>_k.notify_keyval(t,c,0));}})()")
