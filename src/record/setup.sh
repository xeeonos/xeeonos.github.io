cp -a /out/. /; cp -a /src/mkosi.profiles/gnome/mkosi.extra/. /; cp -a /src/branding/system/usr/. /usr/; cp -a /lab/ext/extensions/xshare/files/. / 2>/dev/null
install -m755 /bld/xt/release/xshare /usr/bin/; [ -f /bld/xt/release/xshare-window ] && install -m755 /bld/xt/release/xshare-window /usr/bin/
rm -f /usr/lib/fontconfig/cache/* /etc/fonts/conf.d/05-xeeonos-cache.conf /usr/share/icons/hicolor/icon-theme.cache
glib-compile-schemas /usr/share/glib-2.0/schemas; dconf compile /usr/share/gdm/greeter-dconf-defaults /usr/share/gdm/dconf; fc-cache -f
cat > /usr/lib/os-release <<O
NAME="XeeonOS"
ID=xeeonos
ID_LIKE=arch
PRETTY_NAME="XeeonOS 27"
VERSION="27"
VERSION_ID="27.0"
IMAGE_ID=xeeonos
IMAGE_VERSION="27.0-1S50"
BUILD_ID=20270101
XEEONOS_BUILD="1S50"
XEEONOS_ARCH_SNAPSHOT="2026/12/27"
LOGO=xeeonos
O
grep -n "LOGO" /src/mkosi.conf.d/base/mkosi.postinst
useradd -m -c "Alex Morgan" -G wheel alex; echo alex:alex | chpasswd; useradd -m -c "Emma" emma
echo aurora > /etc/hostname; printf 'PRETTY_HOSTNAME="Aurora"\nCHASSIS=laptop\nHARDWARE_VENDOR="Lumen"\nHARDWARE_MODEL="Lumen Air 14"\n' > /etc/machine-info
echo LANG=en_US.UTF-8 > /etc/locale.conf; ln -sf /usr/share/zoneinfo/Europe/Dublin /etc/localtime
systemctl mask systemd-udevd systemd-udevd-kernel.socket systemd-udevd-control.socket systemd-modules-load systemd-networkd getty@tty1 console-getty systemd-firstboot systemd-resolved gdm iio-sensor-proxy bolt xshared >/dev/null 2>&1
systemctl enable NetworkManager >/dev/null 2>&1; systemctl set-default multi-user.target
loginctl enable-linger alex 2>/dev/null; mkdir -p /var/lib/systemd/linger; touch /var/lib/systemd/linger/alex
ls /usr/lib/systemd/system | grep -i headless; ls /usr/lib/systemd/user | grep -E "gnome-(shell|session)"; cat /usr/share/xeeonos/packages 2>/dev/null | wc -l
