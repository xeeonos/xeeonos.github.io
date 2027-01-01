from drv import *
ev("Main.overview.hide()"); time.sleep(1)
ev("global.get_window_actors().map(a=>a.meta_window).filter(w=>w.get_window_type()==0).forEach(w=>w.delete(0)); Main.messageTray.getSources().forEach(s=>s.destroy())"); time.sleep(1)
ev("globalThis._p??=global.stage.context.get_backend().get_default_seat().create_virtual_device(imports.gi.Clutter.InputDeviceType.POINTER_DEVICE);0")
for m,s in (('l','default'),('d','prefer-dark')):
    spawn("gsettings set org.gnome.desktop.interface color-scheme "+s); time.sleep(2.5)
    spawn('gnome-control-center system xeeonos-extensions'); time.sleep(4); place('org.gnome.Settings',150,60,980,630); time.sleep(1)
    ev("_p.notify_absolute_motion(global.get_current_time()*1000,750,400);0"); time.sleep(.5); ev("Main.overview.hide()"); time.sleep(1.5)
    for i in range(320):
        ev("_p.notify_scroll_continuous(imports.gi.GLib.get_monotonic_time(),0,1,imports.gi.Clutter.ScrollSource.FINGER,0);0"); time.sleep(.02)
    ev("_p.notify_scroll_continuous(imports.gi.GLib.get_monotonic_time(),0,0,imports.gi.Clutter.ScrollSource.FINGER,2);0")
    time.sleep(.3); ev("_p.notify_absolute_motion(global.get_current_time()*1000,1240,20);0"); time.sleep(2.5); shot('ext-'+m)
    w('org.gnome.Settings','w.delete(0)'); time.sleep(.6)
