from drv import *
ws(0); ev("global.get_window_actors().map(a=>a.meta_window).filter(w=>w.get_window_type()==0).forEach(w=>w.delete(0))"); time.sleep(4)
C="Main.panel.statusArea.dateMenu._clockDisplay"
shot('icons-l')
