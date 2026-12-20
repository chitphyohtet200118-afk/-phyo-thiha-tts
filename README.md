# Phyo Thiha / Nilar TTS server

Free own TTS server for Phyo//Clip tool (Microsoft Edge neural voices
my-MM-ThihaNeural / my-MM-NilarNeural via edge-tts), hosted as a
Render free web service. FastAPI only — no Gradio.

## API

- `GET /health` -> `{"ok": true, "voices": ["thiha", "nilar"]}`
- `POST /tts` body `{"text": "မြန်မာစာ", "voice": "thiha"}` -> MP3
  (`voice`: `thiha` or `nilar`)
- `GET /tts?text=...&voice=nilar` -> MP3

CORS is open (`*`) so the phone tool can call it directly.

## Deploy (Render free, phone only)

1. ဒီ repo ထဲကို `app.py`, `requirements.txt`, `render.yaml`, `README.md`
   ၄ ဖိုင်လုံး upload လုပ်
2. Render dashboard -> New -> Web Service -> ဒီ GitHub repo ကို ရွေး
   (သို့ New -> Blueprint ဆိုရင် `render.yaml` ကို သူ့ဟာသူ ဖတ်တယ်)
3. Instance type **Free** ရွေး၊ Create Web Service နှိပ်
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
4. Deploy ပြီးရင် လိပ်စာ: `https://phyo-thiha-tts.onrender.com`
   (နာမည် ယူပြီးသားဆိုရင် နောက်မှာ ဂဏန်းတွေ ပါလာမယ်)
5. စမ်းရန်: အဲ့လိပ်စာ + `/health` ဖွင့်ကြည့်

သတိ: Render free service က ၁၅ မိနစ် အသုံးမပြုရင် အိပ်သွားတယ်၊
ပထမခေါ်ရင် နိုးဖို့ ~၃၀–၆၀ စက္ကန့် ကြာနိုင်တယ်။ Tool က ပထမ
segment မတိုင်ခင် `/health` ခေါ်ပြီး server ကို ကြိုနှိုးထားသင့်တယ်။
