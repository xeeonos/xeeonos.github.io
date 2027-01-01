PATH=$PATH:/lab
ls /usr/share/backgrounds/gnome | tr '\n' ' '
cd /home/alex; mkdir -p Documents/Trips Documents/House Pictures/Holiday Pictures/Family Documents/Recipes Music/Playlists
cat > "Documents/Weekend in Lisbon.md" <<O
# Weekend in Lisbon

Friday
- Train to the airport at 14:10
- Check in at the hotel, then dinner in Alfama

Saturday
- Tram 28 in the morning, before the queue
- Lunch at the market
- Sunset from the Miradouro da Graça

Sunday
- Belém by bike along the river
- Flight home at 19:35

To pack
- Camera and charger
- Rain jacket, just in case
O
for n in "Budget 2027.ods" "Lease.pdf" "Reading list.md" "Guest list.ods" "Meeting notes.md"; do head -c 24000 /dev/urandom | base64 > "Documents/$n"; done
i=0; for f in $(ls /usr/share/backgrounds/gnome/*.jxl | head -14); do i=$((i+1)); djxl $f /tmp/x.png 2>/dev/null; ffmpeg -v error -y -i /tmp/x.png -vf scale=1600:-2 "Pictures/$(basename ${f%.jxl}).jpg"; done; ls Pictures
chown -R alex: /home/alex
a gdbus call --session -d org.gnome.Shell -o /org/gnome/Shell -m org.gnome.Shell.Eval 'const u=Main.panel.statusArea.quickSettings._unsafeMode; u.get_children().forEach(c=>c.destroy()); imports.gi.St.Settings.get().inhibit_animations; imports.gi.St.Settings.get().uninhibit_animations(); imports.gi.St.Settings.get().enable_animations'
