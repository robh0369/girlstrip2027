"""render.py frames|video ... : stills for checking, or a slice of the film piped to ffmpeg"""
import sys,os,json,subprocess as S
from playwright.sync_api import sync_playwright as P
D='/home/claude/vid/';F='/tmp/r/node_modules/@fontsource'
ff=lambda n,w,p:"@font-face{font-family:%s;font-weight:%d;src:url(file://%s/%s)}"%(n,w,F,p)
css=ff('Shrikhand',400,'shrikhand/files/shrikhand-latin-400-normal.woff2')+''.join(ff('Outfit',w,f'outfit/files/outfit-latin-{w}-normal.woff2') for w in(500,600,700))+ff('Doto',900,'doto/files/doto-latin-900-normal.woff2')
nm={d:len(os.listdir(D+'fr/'+d)) for d in os.listdir(D+'fr')}
h=open(D+'video.html',encoding='utf-8').read().replace('/*FONTS*/',css).replace('/*NM*/{}',json.dumps(nm));n=D+f'_v{os.getpid()}.html';open(n,'w',encoding='utf-8').write(h)
with P() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']);g=b.new_page(viewport={'width':1080,'height':1920});g.on('pageerror',lambda e:print('ERR',e));g.goto('file://'+n);print(g.evaluate('window.ready'),flush=True)
    if sys.argv[1]=='frames':
        for t in sys.argv[2].split(','):
            g.evaluate(f'seek({t})');g.screenshot(path=D+f'k/{float(t):05.2f}.jpg',type='jpeg',quality=85)
    else:
        a,z,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        e=S.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -vf scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p -c:v libx264 -preset medium -crf 21 -profile:v high -g 60 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -r 30 {o}'.split(),stdin=S.PIPE)
        for i in range(a,z):
            g.evaluate(f'seek({i/30:.5f})');e.stdin.write(g.screenshot(type='jpeg',quality=93))
        e.stdin.close();print('done',e.wait(),a,z)
os.remove(n)
