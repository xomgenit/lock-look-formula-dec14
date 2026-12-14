import os

OUT = "/output/entry.txt"

ENTRY = """LOCK LOOK-Mira:6 heads tall,round face,amber eyes,bob #2B2118,teal hoodie #0E7C7B,cream scarf #F2E6C9,coral shoes #FF6B57.
1 SHEET:front/3-4/profile+6 expressions+4 poses,white bg;crop face+body refs.Anchor verbatim every prompt:'Mira,round face,amber eyes,bob,teal hoodie,cream scarf,6-head'.Never edit.
2 TEMPLATE:'[anchor][action:1 verb][cam:35mm eye-level push-in][light:window-left 4500K][style:3D clay]--neg extra fingers,face morph,text'.3-5s/shot.
3 LOCK:seed4217;ref0.8,face-ref0.9;LoRA if avail:20 crops,800 steps,w0.7.Same outfit/props/room;last frame=next first frame;match-cut at peak.
4 SOUND:1 TTS voice-ID,pitch+0,150wpm,same accent,max12 words/3s;dialogue first,lip-sync to audio,offset<80ms.Ambience-28dB,music-20dB duck-6dB,SFX on contact.
5 QC:denoise0.35+deflicker,upscale2x1080x1920,interp24-48fps;re-roll drift/flicker>2f.Export H.264,48fps,12Mbps.
FIX drift:face-ref0.95,less motion;flicker:denoise0.25;voice:same ID/seed;outfit:add outfit ref."""


def main():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
