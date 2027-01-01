export SRCDIR=/src DESTDIR=/out BUILDDIR=/bld; mkdir -p /out /bld; git config --global --add safe.directory '*'
pacman -S --needed --noconfirm --disable-download-timeout $(sed -n '/^BuildPackages=/,/^\[/p' /src/mkosi.profiles/gnome/mkosi.conf | grep -E '^ +[a-z]') >/dev/null 2>&1
/src/desktop/build.sh >/lab/desk.log 2>&1 & a=$!
/src/desktop/gnome-control-center/build.sh >/lab/gcc.log 2>&1 & b=$!
/src/apps/build.sh assistant update-notifier >/lab/apps.log 2>&1 & c=$!
wait $a; echo desk $?; wait $b; echo gcc $?; wait $c; echo apps $?
