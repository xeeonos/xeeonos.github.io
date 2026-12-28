cd /tmp/lab/s; O=${1:?site img folder, absolute path}
c(){ ffmpeg -v error -y -i $1.png -vf "crop=$3,scale=1600:-2:flags=lanczos" -c:v libwebp -quality 84 $O/$2.webp; }
for m in l d; do c ext-$m extensions-$m 2120:1320:220:92; for n in updates encryption firewall recovery appearance; do c set-$n-$m $n-$m 2120:1320:220:92; done; c share-$m sharing-$m 1920:1200:320:136; done
c i2 installer 2120:1480:220:98
