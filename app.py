import asyncio
import os

import edge_tts
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response

VOICES = {
    "thiha": "my-MM-ThihaNeural",
    "nilar": "my-MM-NilarNeural",
    "my-mm-thihaneural": "my-MM-ThihaNeural",
    "my-mm-nilarneural": "my-MM-NilarNeural",
}


async def synth(text: str, voice: str) -> bytes:
    voice_id = VOICES.get((voice or "thiha").strip().lower(), VOICES["thiha"])
    last_err = None
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(text, voice_id)
            chunks = []
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    chunks.append(chunk["data"])
            data = b"".join(chunks)
            if len(data) > 1000:
                return data
            last_err = RuntimeError("empty audio")
        except Exception as e:  # noqa: BLE001
            last_err = e
        await asyncio.sleep(1 + attempt)
    raise last_err or RuntimeError("tts failed")


app = FastAPI(title="Phyo Thiha/Nilar TTS")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {"ok": True, "service": "phyo-thiha-tts", "voices": ["thiha", "nilar"]}


@app.get("/health")
async def health():
    return {"ok": True, "voices": ["thiha", "nilar"]}


@app.post("/tts")
async def tts_post(req: Request):
    try:
        body = await req.json()
    except Exception:  # noqa: BLE001
        return JSONResponse({"error": "invalid json"}, status_code=400)
    text = (body.get("text") or "").strip()
    if not text:
        return JSONResponse({"error": "text required"}, status_code=400)
    try:
        data = await synth(text[:1000], body.get("voice") or "thiha")
    except Exception as e:  # noqa: BLE001
        return JSONResponse({"error": str(e)}, status_code=502)
    return Response(content=data, media_type="audio/mpeg")


@app.get("/tts")
async def tts_get(text: str, voice: str = "thiha"):
    if not text.strip():
        return JSONResponse({"error": "text required"}, status_code=400)
    try:
        data = await synth(text[:1000], voice)
    except Exception as e:  # noqa: BLE001
        return JSONResponse({"error": str(e)}, status_code=502)
    return Response(content=data, media_type="audio/mpeg")


if __name__ == "__main__":
    import uvicorn

    # Render injects PORT; 10000 is Render's default for local runs too.
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "10000")))
