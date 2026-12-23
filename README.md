# My Video Downloader

Self-hosted video downloader powered by **yt-dlp**.

Supports YouTube, Instagram, Facebook, Twitter/X and many more sites.

## Two Ways to Use

### 1. Web App (GitHub Pages + Backend)

1. Deploy the backend (`app.py`) on **Render** or **Railway**
2. Update `BACKEND_URL` in `index.html`
3. Enable GitHub Pages (Settings → Pages → Deploy from main branch)

**Backend Deploy Commands:**
- Build: `pip install -r requirements.txt`
- Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`

> Note: Free cloud IPs get rate-limited by YouTube/Instagram frequently.

### 2. Termux on Android (Recommended for personal use)

```bash
pkg update && pkg upgrade -y
pkg install python ffmpeg -y
pip install -U yt-dlp
termux-setup-storage
```

**Direct download:**
```bash
yt-dlp -P "~/storage/shared/Download" "VIDEO_URL"
```

**Share Menu Integration:**

```bash
mkdir -p ~/.config/termux/url-opener
nano ~/.config/termux/url-opener/handler.sh
```

Paste this:
```bash
#!/data/data/com.termux/files/usr/bin/bash
url="$1"
yt-dlp -P "~/storage/shared/Download" --no-playlist "$url"
```

Then:
```bash
chmod +x ~/.config/termux/url-opener/handler.sh
```

Ab kisi bhi app se Share → Termux select karo. Video Downloads folder mein save ho jayega.

## Important Notes

- Only use for personal content or Creative Commons / permitted videos.
- DRM protected content (Netflix, Hotstar, etc.) cannot be downloaded.
- Keep yt-dlp updated: `pip install -U yt-dlp`

---

Made for personal use.
