# lines of the take: start end offset
V=voice/v2/f_laura617.mp3; f=""; n=0; m=""
while read a b o; do d=$(awk "BEGIN{printf \"%d\",($a+$o)*1000}"); f+="[0:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,areverse,afade=t=in:d=0.05,areverse,aresample=48000,aformat=channel_layouts=stereo,adelay=$d|$d[s$n];"; m+="[s$n]"; n=$((n+1)); done <<X
0.20 5.70 0
5.75 13.40 0.4
13.55 21.95 0.6
22.05 28.80 1.0
28.90 36.15 1.35
36.30 43.10 1.9
43.20 48.90 2.1
X
ffmpeg -v error -y -i $V -filter_complex "$f${m}amix=inputs=$n:normalize=0,apad=whole_dur=52.5,atrim=0:52.5,highpass=f=80,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=6:release=120:makeup=2,loudnorm=I=-16:TP=-2:LRA=9,aresample=48000[v]" -map "[v]" voice.wav
ffmpeg -v error -y -i music.wav -i voice.wav -filter_complex "[0:a]aresample=48000,volume=-7dB,equalizer=f=2500:t=q:w=1:g=-2[m];[1:a]asplit[v][k];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[d];[d][v]amix=inputs=2:normalize=0,alimiter=limit=0.89,loudnorm=I=-14:TP=-1.2:LRA=11,aresample=48000[o]" -map "[o]" mix.wav
