systemctl unmask xshared 2>/dev/null; systemd-sysusers; systemctl daemon-reload; systemctl start xshared; systemctl is-active xshared; xshare name Aurora
pkill -f peers.py; setsid python3 /lab/peers.py >/lab/peers.log 2>&1 & 
/lab/a pkill -f gnome-software; sleep 2; xshare list 2; nmcli device; id xshare
