from drv import *
ws(0); ev("global.get_window_actors().map(a=>a.meta_window).filter(w=>w.get_window_type()==0).forEach(w=>w.delete(0)); Main.messageTray.getSources().forEach(s=>s.destroy())"); time.sleep(1)
P=dict(updates='system xeeonos-updates',extensions='system xeeonos-extensions',encryption='privacy xeeonos-encryption',firewall='privacy xeeonos-firewall',recovery='system xeeonos-recovery',appearance='background')
for m,s in (('l','default'),('d','prefer-dark')):
    spawn("gsettings set org.gnome.desktop.interface color-scheme "+s); time.sleep(2.5)
    for n,c in P.items():
        spawn('gnome-control-center '+c); time.sleep(2.6); place('org.gnome.Settings',150,60,980,630); time.sleep(.8); shot(f'set-{n}-{m}')
        w('org.gnome.Settings','w.delete(0)'); time.sleep(.5)
    spawn("xshare-window '/home/alex/Pictures/Amber.jpg' '/home/alex/Pictures/Fold.jpg'"); time.sleep(3.5); place('org.xeeonos.Sharing',400,90,480,560); time.sleep(.8); shot('share-'+m); w('org.xeeonos.Sharing','w.delete(0)'); time.sleep(.5)
spawn("gsettings set org.gnome.desktop.interface color-scheme default")
