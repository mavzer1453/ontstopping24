import sys, subprocess
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; lang=sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto(f"file:///home/claude/reel/reel.html?lang={lang}")
    total=pg.evaluate("TOTAL")
    if mode=="test":
        for t in [1.8,3.6,6.5,9.3,11.6,14.5,17.4,22]:
            pg.evaluate(f"render({t})"); pg.screenshot(path=f"/home/claude/reel/fr_{t}.jpg",type="jpeg",quality=80)
        print(total)
    else:
        n=int(total*30)
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-",
            "-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart",f"/home/claude/reel/tmp_{lang}.mp4"],stdin=subprocess.PIPE)
        for k in range(n):
            pg.evaluate(f"render({k/30})")
            ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
        ff.stdin.close(); rc=ff.wait(); print("frames",n,"rc",rc)
    b.close()
