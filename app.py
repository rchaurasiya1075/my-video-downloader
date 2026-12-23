from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import yt_dlp

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class VideoRequest(BaseModel):
    url: str

@app.post("/extract")
def extract_video(data: VideoRequest):
    ydl_opts = {
        "format": "best[ext=mp4]/best",
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(data.url, download=False)

            download_url = info.get("url")

            # Fallback: look for best mp4 format
            if not download_url and "formats" in info:
                for f in reversed(info["formats"]):
                    if f.get("ext") == "mp4" and f.get("url"):
                        download_url = f["url"]
                        break

            if not download_url:
                raise Exception("Direct download URL not found")

            return {
                "title": info.get("title", "Video"),
                "download_url": download_url,
                "thumbnail": info.get("thumbnail"),
                "duration": info.get("duration"),
            }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
