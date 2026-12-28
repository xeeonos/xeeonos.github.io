from drv import *
w('Sharing','w.delete(0)')
spawn("sh -c 'XEEONOS_XCTL=/lab/xctl exec xeeonos-assistant --install --tour > /tmp/as.log 2>&1'"); time.sleep(4); print(wins()); shot('i0')
for i in range(1,7): time.sleep(9.6); shot(f'i{i}')
