install -m755 /lab/xctl /usr/bin/xctl
ln -sf /usr/share/zoneinfo/Australia/Perth /etc/localtime
printf 'PRETTY_HOSTNAME="Aurora"\nCHASSIS=desktop\nHARDWARE_VENDOR="Lumen"\nHARDWARE_MODEL="Lumen Studio"\n' > /etc/machine-info; hostnamectl >/dev/null; systemctl restart systemd-hostnamed
mkdir -p /etc/systemd/user/org.gnome.Shell@.service.d
printf '[Service]\nExecStart=\nExecStart=/usr/bin/gnome-shell --headless --unsafe-mode --mode=%%i --virtual-monitor %s\n' ${MON:-2560x1600} > /etc/systemd/user/org.gnome.Shell@.service.d/x.conf
systemctl --global enable xeeonos-desktop-files.service 2>&1 | tail -1
mkdir -p /etc/dconf/db/local.d /etc/dconf/profile; printf 'user-db:user\nsystem-db:local\n' > /etc/dconf/profile/user
cat > /etc/dconf/db/local.d/00 <<O
[org/gnome/shell]
welcome-dialog-last-shown-version='999'
favorite-apps=['org.gnome.Nautilus.desktop', 'firefox.desktop', 'org.gnome.Ptyxis.desktop', 'org.gnome.Calendar.desktop', 'org.gnome.clocks.desktop', 'org.gnome.Weather.desktop', 'org.gnome.Software.desktop', 'org.gnome.Settings.desktop']
[org/gnome/desktop/session]
idle-delay=uint32 0
[org/gnome/desktop/screensaver]
lock-enabled=false
[org/gnome/desktop/notifications]
show-banners=true
O
dconf update
systemctl unmask gdm 2>/dev/null; systemctl daemon-reload; systemctl start gnome-headless-session@alex
