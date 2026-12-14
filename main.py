import os

ENTRY = """LOCK THE LOOK:
1 REF: front/side/back,6expr,3poses. [CHAR]=Nia,round face,gap tooth,black bob#14161F,mustard hoodie#E8A317,teal scarf#0E7C7B,4-heads. Freeze ref.png.
2 LOCK/shot: [CHAR]+ref.png char-ref0.85/LoRA0.75,seed421337,CFG6.5,steps32,denoise0.35; same wardrobe/props/bg;1 var/shot.
3 PROMPT:"[CHAR]+[ACTION]+[CAMERA 35mm dolly5s]+[LIGHT window-left3200K]+[STYLE flat2D cel]+[BG same]" Neg:"new face,colour change,extra fingers,morph". Reject if hue shifts,tooth gone,>4.2heads.
4 CONTINUITY: last frame N=first ref N+1; match eyeline/direction; cut-on-action/6f dissolve; log seed+prompt.
5 VOICE: 1 clone/TTS girl10y pitch+2st rate0.95,1 session,-16LUFS/-1dBTP,<=12words/4s; viseme lip-sync,-40ms if late. Ambience-28dB,music-22dB duck-6dB,SFX on contact,room-tone unbroken.
6 FINISH: 832x468@12fps>RIFE24fps>upscale2x>1280x720,deflicker0.3. H.264 CRF18,AAC192k48kHz.
7 FIX: drift>ref0.9/CFG5.5/denoise0.25; flicker>seed+deflicker; morph>[CHAR] first; lips>shorten line; hands>crop/hide."""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
