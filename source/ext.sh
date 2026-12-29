n=$1; id=$2; ss=$3; d=$4; w=$5; h=$6; x=$7; sp=$8; g=$9; for r in ../hi ../../v2/hi ../clip ../../v2/clip; do [ -f $r/$id.mp4 ] && { f=$r/$id.mp4; break; }; done; mkdir -p fr/$n
G="eq=contrast=1.05:saturation=1.12"; [ $g = night ] && G="eq=contrast=1.15:saturation=.55:brightness=-.05,colorbalance=rs=.16:bs=.28:gs=-.06:rm=.12:bm=.2:gm=-.06"
ffmpeg -v error -y -ss $ss -i $f -t $(awk "BEGIN{print $d*$sp+.2}") -vf "setpts=PTS/$sp,fps=24,scale=$w:$h:force_original_aspect_ratio=increase:flags=lanczos,crop=$w:$h:(iw-$w)*$x:(ih-$h)/2,unsharp=5:5:.5,$G" -q:v 3 fr/$n/%03d.jpg
