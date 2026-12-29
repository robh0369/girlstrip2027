# render.sh out times port [html] [w h]
S=$(cygpath -w "$PWD"); FF=$(cygpath -w "$(readlink -f "$(which ffmpeg)")"); U="file:///$(cygpath -m "$PWD/${4:-video.html}")"
powershell -NoProfile -ExecutionPolicy Bypass -Command "Add-Type -Path '$S\\tools\\render.cs'; [Render]::Run('$U','$S\\$1','$2',$3,'$FF',${5:-1080},${6:-1920})"
