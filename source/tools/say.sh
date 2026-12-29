# say.sh outname voiceId stability seed "text" : one line, v4. Appends cost to cost.log
R="$(cd "$(dirname "$0")/.." && pwd)"; cd "$R"; set -a; . <(tr -d '\r' < ~/guystrip2027/.env); set +a
printf '{"model_id":"eleven_v4","language_code":"en","seed":%s,"voice_settings":{"stability":%s,"similarity_boost":0.75},"text":"%s"}' "$4" "$3" "$5" > t3/$1.json
c=$(curl -s -m 50 -D t3/$1.h -w '%{http_code}' -H "xi-api-key: $ELEVENLABS_API_KEY" -H 'Content-Type: application/json' -d @t3/$1.json "https://api.elevenlabs.io/v1/text-to-speech/$2?output_format=mp3_44100_128" -o t3/$1.mp3)
k=$(grep -i '^character-cost' t3/$1.h | tr -dc '0-9'); echo "$1 $c cost ${k:-0}" | tee -a cost.log; [ "$c" = 200 ] || { head -c 300 t3/$1.mp3; echo; }
