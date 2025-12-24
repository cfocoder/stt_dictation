import subprocess
import tempfile
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

def beep(freq, dur=0.12):
    subprocess.run(
        ["play", "-nq", "synth", str(dur), "sine", str(freq)],
        check=False,
    )

with tempfile.NamedTemporaryFile(suffix=".wav") as f:
    beep(1200)  # 🎙️ start

    try:
        subprocess.run(
            ["rec", "-q", f.name, "rate", "16000", "channels", "1"],
            check=True,
        )
    except KeyboardInterrupt:
        pass

    beep(600)  # ⏹️ stop

    with open(f.name, "rb") as audio:
        r = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio,
        )
        text = r.text.strip()

subprocess.run(
    ["wl-copy"],
    input=text,
    text=True,
    check=True,
)

# ✅ READY
beep(1500)
