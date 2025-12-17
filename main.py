import requests
from bs4 import BeautifulSoup
import re
import time
import os
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn, DownloadColumn, TransferSpeedColumn
from rich.theme import Theme

# Custom theme for a premium feel
custom_theme = Theme({
    "info": "cyan",
    "success": "bold green",
    "warning": "yellow",
    "error": "bold red",
    "highlight": "magenta",
    "title": "bold white on blue",
})

console = Console(theme=custom_theme)

def clean_filename(text):
    """Sanitize filename by removing illegal chars."""
    if not text:
        return ""
    # Replace illegal chars with underscore
    clean = re.sub(r'[<>:"/\\|?*]', '_', text)
    # Remove excessive underscores or whitespace
    clean = re.sub(r'\s+', ' ', clean).strip()
    return clean

def download_video(video_url):
    client = requests.Session()
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:130.0) Gecko/20100101 Firefox/130.0",
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.5",
    }

    console.print(f"[info]Processing:[/info] [underline]{video_url}[/underline]")

    with console.status("[bold cyan]Connecting to server...", spinner="dots"):
        # 1. Get Token
        try:
            response = client.get("https://ssstik.io/en-1", headers=headers)
            tt_token_match = re.search(r's_tt\s*=\s*["\']([^"\']+)["\']', response.text)
            if not tt_token_match:
                console.print("[error]Could not find token on ssstik.io[/error]")
                return False, None
            tt_value = tt_token_match.group(1)
        except Exception as e:
            console.print(f"[error]Connection error: {e}[/error]")
            return False, None

        # 2. Fetch Download Link
        post_headers = headers.copy()
        post_headers.update({
            "Hx-Request": "true",
            "Hx-Target": "target",
            "Hx-Current-Url": "https://ssstik.io/en-1",
            "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
            "Referer": "https://ssstik.io/en-1"
        })

        payload = {
            "id": video_url,
            "locale": "en",
            "tt": tt_value, 
        }

        try:
            res = client.post("https://ssstik.io/abc?url=dl", data=payload, headers=post_headers)
            soup = BeautifulSoup(res.text, 'html.parser')
            
            target_link = soup.select_one('a.download_link.without_watermark')
            if not target_link:
                target_link = soup.select_one('a.download_link')
                
            if not target_link:
                console.print("[error]Could not find download button. The link might be private/invalid.[/error]")
                return False, None

            download_url = target_link['href']
            
            # Extract Metadata
            author_div = soup.select_one("div.pure-u-18-24.pd-lr h2")
            desc_div = soup.select_one("div.pure-u-18-24.pd-lr p.maintext")
            
            author = author_div.text.strip() if author_div else "Unknown"
            desc = desc_div.text.strip() if desc_div else ""
            
        except Exception as e:
            console.print(f"[error]Parsing error: {e}[/error]")
            return False, None

    # 3. Prepare Filename
    clean_author = clean_filename(author)
    clean_desc = clean_filename(desc)
    
    # Truncate description
    if len(clean_desc) > 50:
        clean_desc = clean_desc[:50] + "..."

    if not clean_desc:
        try:
            video_id = re.search(r'video/(\d+)', video_url).group(1)
            filename = f"{clean_author}_{video_id}.mp4"
        except:
            filename = f"tiktok_{int(time.time())}.mp4"
    else:
        filename = f"{clean_author} - {clean_desc}.mp4"

    console.print(f"\n[highlight]Author:[/highlight] {author}")
    console.print(f"[highlight]Description:[/highlight] {desc}")
    console.print(f"[highlight]Saving as:[/highlight] {filename}\n")

    # 4. Download with Progress Bar
    cdn_headers = headers.copy()
    cdn_headers.update({
        "Referer": "https://ssstik.io/",
        "Accept": "video/webm,video/ogg,video/*;q=0.9,application/ogg;q=0.7,audio/*;q=0.6,*/*;q=0.5",
    })



    try:
        video_res = client.get(download_url, headers=cdn_headers, stream=True)
        total_size = int(video_res.headers.get('content-length', 0))
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            BarColumn(),
            TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
            DownloadColumn(),     # Shows 1.5/5.0 MB
            TransferSpeedColumn(), # Shows 2.1 MB/s
            TimeRemainingColumn(),
            console=console
        ) as progress:
            task = progress.add_task("[cyan]Downloading...", total=total_size)
            
            with open(filename, "wb") as f:
                for chunk in video_res.iter_content(chunk_size=1024*1024):
                    if chunk:
                        f.write(chunk)
                        progress.update(task, advance=len(chunk))
                        
        console.print(f"[success]Success! Video saved successfully.[/success]\n")
        
        # Return success and video_id for history
        try:
             # Try getting ID from filename or url
             vid_id = re.search(r'video/(\d+)', video_url).group(1)
             return True, vid_id
        except:
             return True, None
        
    except Exception as e:
        console.print(f"[error]Download failed: {e}[/error]")
        return False, None

# History file configuration
HISTORY_FILE = "download_history.txt"

def load_history():
    """Load downloaded video IDs from history file."""
    if not os.path.exists(HISTORY_FILE):
        return set()
    with open(HISTORY_FILE, "r", encoding="utf-8") as f:
        return set(line.strip() for line in f if line.strip())

def save_to_history(video_id):
    """Append a video ID to the history file."""
    with open(HISTORY_FILE, "a", encoding="utf-8") as f:
        f.write(f"{video_id}\n")

if __name__ == "__main__":
    console.print("\n[bold white on blue] TikTok Video Downloader [/bold white on blue]")
    console.print("[blue]https://github.com/devtint/TiktokVideoDownload[/blue]\n")
    
    downloaded_ids = load_history()
    console.print(f"[info]Loaded {len(downloaded_ids)} videos from history.[/info]")

    while True:
        url = console.input("\n[bold yellow]Enter TikTok URL[/bold yellow] (or [bold red]q[/bold red] to quit): ").strip()
        if url.lower() == 'q':
            console.print("[bold blue]Goodbye![/bold blue]")
            break
        if not url:
            continue
        
        # Extract ID for history check before doing network requests
        try:
            video_id_match = re.search(r'video/(\d+)', url)
            if video_id_match:
                vid_id = video_id_match.group(1)
                if vid_id in downloaded_ids:
                    console.print(f"[warning]Video {vid_id} was already downloaded![/warning]")
                    confirm = console.input("[yellow]Download again? (y/n): [/yellow]").lower()
                    if confirm != 'y':
                        continue
        except:
            pass 

        success, dl_id = download_video(url)
        if success and dl_id:
            save_to_history(dl_id)
            downloaded_ids.add(dl_id)
