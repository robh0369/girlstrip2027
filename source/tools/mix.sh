# mix3.sh dir out : places the seven lines, evens loudness, ducks the music. Lines: file offset target-LUFS
D=$1; O=$2; f=""; m=""; in=""; n=0
while read i off lu; do a="$D/$i"; [ -f "$a" ] || a="$D/$i.mp3"; [ -f "$a" ] || a="$D/${i#?}.wav"; l=$(ffmpeg -hide_banner -i "$a" -af ebur128 -f null - 2>&1 | grep 'I:' | tail -1 | tr -s ' ' | cut -d' ' -f3); g=$(awk "BEGIN{print $lu-($l)}"); d=$(awk "BEGIN{printf \"%d\",$off*1000}"); in+=" -i $a"; f+="[$n:a]aresample=48000,aformat=channel_layouts=mono,afade=t=in:d=0.01,areverse,afade=t=in:d=0.05,areverse,volume=${g}dB,adelay=$d[s$n];"; m+="[s$n]"; n=$((n+1)); done <<X
$(cat offsets.txt)
X
ffmpeg -v error -y $in -filter_complex "$f${m}amix=inputs=$n:normalize=0,apad=whole_dur=55.8,atrim=0:55.8,highpass=f=75,equalizer=f=220:t=q:w=1:g=-1,equalizer=f=3200:t=q:w=1.2:g=1.2,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=140:makeup=1.6,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000,aformat=channel_layouts=stereo[v]" -map "[v]" $O.voice.wav
ffmpeg -v error -y -i music3.wav -i $O.voice.wav -filter_complex "[0:a]aresample=48000,volume=-8dB,equalizer=f=2500:t=q:w=1:g=-2.5[m];[1:a]asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[d];[d][v]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000,atrim=0:55.5[o]" -map "[o]" $O.wav
