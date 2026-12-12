"""Validate TVBox's IPTV list; replace it only after a complete, valid fetch."""
import argparse, json, os, re, sys, tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen, Request

LIMIT=2_000_000
ROOT=Path(__file__).resolve().parents[1]
LIST=ROOT/"live/channels.m3u"
def public_https(raw):
    u=urlsplit(raw)
    if u.scheme!="https" or not u.hostname or u.username or u.password or u.query or u.fragment:
        raise ValueError("Use an HTTPS URL without login data, query strings or fragments.")
def playlist(data):
    if not data or len(data)>LIMIT: raise ValueError("Empty or oversized playlist")
    lines=[x.strip() for x in data.decode("utf-8-sig").splitlines() if x.strip()]
    if not lines or lines[0].split()[0] != "#EXTM3U": raise ValueError("Missing M3U header")
    if any(x.startswith("#EXT-X-") for x in lines): raise ValueError("Expected an IPTV channel list, not an HLS rendition manifest")
    if any(re.search(r"\b(cookie|authorization|bearer)\b",x,re.I) or x.startswith(("#EXTVLCOPT","#KODIPROP","#EXTHTTP")) for x in lines):
        raise ValueError("Cookie, credential, or player-specific instructions are not allowed")
    pending=False
    channels=set()
    for x in lines[1:]:
        if x.startswith("#EXTINF:"):
            if pending: raise ValueError("Channel is missing a URL")
            pending=True
        elif not x.startswith("#"):
            if not pending: raise ValueError("URL is missing channel metadata")
            public_https(x)
            channels.add(x)
            pending=False
    if pending or not channels: raise ValueError("Playlist is empty or truncated")
    return len(channels)
def refresh(source):
    public_https(source)
    with urlopen(Request(source,headers={"User-Agent":"TVBox-config-updater/1.0"}),timeout=25) as response:
        public_https(response.geturl())
        data=response.read(LIMIT+1)
    count=playlist(data)
    if data!=LIST.read_bytes():
        fd,name=tempfile.mkstemp(dir=LIST.parent)
        try:
            with os.fdopen(fd,"wb") as out: out.write(data)
            os.replace(name,LIST)
        finally:
            Path(name).unlink(missing_ok=True)
    return count
def run():
    cfg=json.loads((ROOT/"config.json").read_text(encoding="utf-8"))
    assert cfg["sites"]==[]
    for live in cfg["lives"]: public_https(live["url"])
    current=playlist(LIST.read_bytes())
    source=os.environ.get("UPSTREAM_M3U_URL","").strip()
    print(f"Validated: {refresh(source) if source else current} channel URL(s).")
if __name__=="__main__":
    try: run()
    except Exception as error:
        print(f"Update refused ({type(error).__name__}); original playlist preserved.",file=sys.stderr)
        sys.exit(1)
