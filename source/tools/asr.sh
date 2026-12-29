# asr.sh file... : transcript of each file
W="$(cd "$(dirname "$0")" && pwd)"; mkdir -p "$W/out"; cd "$W"
for f in "$@"; do o=out/$(echo "$f" | md5sum | cut -c1-10).txt; ffmpeg -hide_banner -v error -y -i "$f" -af "aresample=16000,aformat=channel_layouts=mono,apad=pad_dur=1,whisper=model=small.en.bin:language=en:queue=30:use_gpu=false:destination=$o:format=text" -f null - 2>/dev/null; echo "$(basename "$f"): $(paste -sd' ' $o)"; done
