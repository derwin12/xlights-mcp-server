"""Upload a house preview video to YouTube using the .txt that sits beside it.

    python scripts/youtube_upload.py "path/to/Song - House Preview.mp4" [--public|--unlisted]

The .txt (same name, .txt extension) has sections TITLE / DESCRIPTION / TAGS /
SETTINGS (Playlist: ..., Audience: Not made for kids). A .jpg/.png with the
same name is used as the thumbnail if present. Default visibility is private.

One-time setup: put the OAuth client JSON from Google Cloud (YouTube Data API
v3, "Desktop app" client) at %APPDATA%\\xlights-youtube\\client_secret.json.
The first run opens a browser to approve access; the token is saved next to it.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

SCOPES = ["https://www.googleapis.com/auth/youtube"]
CONFIG_DIR = Path(os.environ.get("APPDATA", Path.home())) / "xlights-youtube"
CLIENT_SECRET = CONFIG_DIR / "client_secret.json"
TOKEN = CONFIG_DIR / "token.json"
LOG = CONFIG_DIR / "uploads.log"
SECTIONS = ("TITLE", "DESCRIPTION", "TAGS", "SETTINGS")


def parse_txt(path: Path) -> dict:
    sections: dict[str, list[str]] = {}
    current = None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        if line.strip() in SECTIONS:
            current = line.strip()
            sections[current] = []
        elif current:
            sections[current].append(line)
    text = {k: "\n".join(v).strip() for k, v in sections.items()}
    settings = {}
    for line in text.get("SETTINGS", "").splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            settings[k.strip().lower()] = v.strip()
    tags = [t.strip() for t in text.get("TAGS", "").split(",") if t.strip()]
    return {
        "title": text.get("TITLE", "")[:100] or path.stem,
        "description": text.get("DESCRIPTION", "")[:5000],
        "tags": tags,
        "playlist": settings.get("playlist", ""),
        "for_kids": "not made for kids" not in settings.get("audience", "not made for kids").lower(),
    }


def get_service():
    if not CLIENT_SECRET.exists():
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        sys.exit(f"Missing {CLIENT_SECRET}\nDownload the OAuth client JSON from Google Cloud and save it there.")
    creds = None
    if TOKEN.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
            except Exception:
                creds = None
        if not creds or not creds.valid:
            flow = InstalledAppFlow.from_client_secrets_file(str(CLIENT_SECRET), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN.write_text(creds.to_json(), encoding="utf-8")
    return build("youtube", "v3", credentials=creds)


def find_or_create_playlist(yt, title: str) -> str:
    req = yt.playlists().list(part="snippet", mine=True, maxResults=50)
    while req:
        resp = req.execute()
        for item in resp.get("items", []):
            if item["snippet"]["title"].strip().lower() == title.lower():
                return item["id"]
        req = yt.playlists().list_next(req, resp)
    resp = yt.playlists().insert(
        part="snippet,status",
        body={"snippet": {"title": title}, "status": {"privacyStatus": "public"}},
    ).execute()
    print(f"Created playlist '{title}'")
    return resp["id"]


def upload(yt, video: Path, meta: dict, privacy: str) -> str:
    body = {
        "snippet": {
            "title": meta["title"],
            "description": meta["description"],
            "tags": meta["tags"],
            "categoryId": "24",  # Entertainment
        },
        "status": {"privacyStatus": privacy, "selfDeclaredMadeForKids": meta["for_kids"]},
    }
    media = MediaFileUpload(str(video), chunksize=16 * 1024 * 1024, resumable=True, mimetype="video/mp4")
    req = yt.videos().insert(part="snippet,status", body=body, media_body=media)
    response, retries = None, 0
    while response is None:
        try:
            status, response = req.next_chunk()
            if status:
                print(f"\r  uploading {status.progress() * 100:5.1f}%", end="", flush=True)
            retries = 0
        except HttpError as e:
            if e.resp.status in (500, 502, 503, 504) and retries < 8:
                retries += 1
                time.sleep(2 ** retries)
                continue
            raise
        except (ConnectionError, TimeoutError, OSError):
            if retries >= 8:
                raise
            retries += 1
            time.sleep(2 ** retries)
    print("\r  uploading 100.0%")
    return response["id"]


def add_to_playlist(yt, vid: str, title: str) -> None:
    # A just-created playlist or just-uploaded video can reject the insert
    # for a few seconds ("Requested entity already exists"), so retry.
    pl = None
    for attempt in range(5):
        try:
            pl = pl or find_or_create_playlist(yt, title)
            yt.playlistItems().insert(part="snippet", body={"snippet": {
                "playlistId": pl, "resourceId": {"kind": "youtube#video", "videoId": vid}}}).execute()
            print(f"  added to playlist '{title}'")
            return
        except HttpError as e:
            if attempt == 4:
                print(f"  playlist step failed: {e.reason}")
            else:
                time.sleep(5 * (attempt + 1))


def _key(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", s.lower())


def fill(yt, folder: Path) -> None:
    """Apply each .txt in folder to the channel video whose title is still its file name
    (how YouTube Studio titles a hand upload; it turns ' - ' into spaces)."""
    txts = {_key(t.stem): t for t in folder.glob("*.txt")}
    up = yt.channels().list(part="contentDetails", mine=True).execute()[
        "items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    req = yt.playlistItems().list(part="snippet", playlistId=up, maxResults=50)
    found = 0
    while req:
        resp = req.execute()
        for it in resp["items"]:
            vid, title = it["snippet"]["resourceId"]["videoId"], it["snippet"]["title"]
            txt = txts.get(_key(title))
            if not txt:
                continue
            found += 1
            meta = parse_txt(txt)
            try:
                cur = yt.videos().list(part="snippet", id=vid).execute()["items"][0]["snippet"]
                yt.videos().update(part="snippet", body={"id": vid, "snippet": {
                    "title": meta["title"], "description": meta["description"], "tags": meta["tags"],
                    "categoryId": cur.get("categoryId", "24")}}).execute()
            except HttpError as e:
                if "quota" in str(e).lower():
                    print(f"Daily API quota used up at '{txt.stem}'. Run --fill again after midnight "
                          "Pacific; it picks up the videos still titled with their file name.")
                    return
                raise
            print(f"{txt.stem}\n  https://youtu.be/{vid}: title, description, tags set")
            if meta["playlist"]:
                add_to_playlist(yt, vid, meta["playlist"])
        req = yt.playlistItems().list_next(req, resp)
    if not found:
        print("No uploaded video still carries a file-name title matching a .txt in", folder)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="*", type=Path)
    ap.add_argument("--fill", type=Path, metavar="FOLDER",
                    help="for videos uploaded by hand in YouTube Studio: set title/description/tags/playlist "
                         "from the matching .txt in FOLDER (no upload, ~100 quota units each)")
    vis = ap.add_mutually_exclusive_group()
    vis.add_argument("--public", action="store_const", dest="privacy", const="public")
    vis.add_argument("--unlisted", action="store_const", dest="privacy", const="unlisted")
    ap.set_defaults(privacy="private")
    args = ap.parse_args()
    if not args.videos and not args.fill:
        ap.error("give video files to upload, or --fill FOLDER")

    yt = get_service()
    if args.fill:
        fill(yt, args.fill)
    for video in args.videos:
        video = video.resolve()
        txt = video.with_suffix(".txt")
        if not video.exists():
            print(f"SKIP {video}: not found")
            continue
        meta = parse_txt(txt) if txt.exists() else {
            "title": video.stem[:100], "description": "", "tags": [], "playlist": "", "for_kids": False}
        if not txt.exists():
            print(f"  (no {txt.name}; using the file name as title)")
        print(f"{video.name}\n  title: {meta['title']}\n  {video.stat().st_size / 1e6:.0f} MB, {args.privacy}")
        vid = upload(yt, video, meta, args.privacy)
        url = f"https://youtu.be/{vid}"
        print(f"  done: {url}")

        for ext in (".jpg", ".jpeg", ".png"):
            thumb = video.with_suffix(ext)
            if thumb.exists():
                try:
                    yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(thumb))).execute()
                    print(f"  thumbnail: {thumb.name}")
                except HttpError as e:
                    print(f"  thumbnail skipped ({e.reason}) - the channel may need phone verification")
                break

        if meta["playlist"]:
            add_to_playlist(yt, vid, meta["playlist"])

        with LOG.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"time": datetime.now().isoformat(timespec="seconds"),
                                "file": str(video), "id": vid, "url": url, "privacy": args.privacy}) + "\n")


if __name__ == "__main__":
    main()
