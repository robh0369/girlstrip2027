# name id start outdur w h xfrac speed rev
while read n id ss d w h x sp rev; do [ -z "$n" ] && continue
f=src/$id.mp4; [ $id = cat ] && f=/home/claude/girlstrip2027/videos/cat.mp4
mkdir -p fr/$n; rm -f fr/$n/*; L=$(awk "BEGIN{print $d*$sp+.15}"); R=""; [ "$rev" = r ] && R="reverse,"
ffmpeg -v error -y -ss $ss -t $L -i $f -an -vf "setpts=(PTS-STARTPTS)/$sp,fps=30,${R}scale=$w:$h:force_original_aspect_ratio=increase:flags=lanczos,crop=$w:$h:(iw-$w)*$x:(ih-$h)*$([ $n = bean ] && echo .2 || echo .5),eq=contrast=1.05:saturation=1.14" -q:v 3 fr/$n/%03d.jpg </dev/null
echo "$n $(ls fr/$n | wc -l)"; done <<X
dop 18398818 3.9 1.9 1080 1920 .5 1 r
dow 18398818 0.3 1.7 1080 1920 .5 1 -
who 14127737 1.55 2.3 1080 1920 .5 1 -
arr 12121942 9.6 2.2 1080 1920 .5 1.9 -
loop 13997781 9 1.5 1080 1920 .5 3 -
pond 16817523 0 2.8 1080 1920 .5 1 -
boat 13886118 0 2.0 1080 954 .5 1 -
bean 15844367 1 1.8 1080 954 .5 1 -
pass 18398818 14 1.7 1080 1920 .5 1.6 -
shop 8345809 5 2.7 1080 1920 .5 1.2 -
clnk 3402684 0.4 1.15 1080 1920 .5 1 -
conf 6396130 1 1.6 1080 1920 .5 1 -
past 5930359 3 2.0 1080 954 .5 1.6 -
trk 12121942 0 2.4 1080 1920 .5 1 -
one 13997781 20 1.3 1080 1920 .5 3 -
dcl 18398818 3.5 2.1 1080 1920 .5 1 -
dep 18398818 8.4 2.9 1080 1920 .5 1.6 -
sat 12121942 13.6 1.8 1080 1920 .5 1.4 -
cat cat 0 1.5 1080 1080 .5 1 -
X
