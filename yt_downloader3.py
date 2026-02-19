import yt_dlp
import os

def download_youtube():
    url = input("Enter YouTube URL (video or playlist): ").strip()
    mode = input("Download as (mp4/mp3): ").strip().lower()

    out_dir = "downloads/video"
    os.makedirs(out_dir, exist_ok=True)

    # Basic config
    base_opts = {
        'outtmpl': f'{out_dir}/%(title)s.%(ext)s',
        'noplaylist': False,
        'quiet': False,
        'ignoreerrors': True,
        'concurrent_fragment_downloads': 5,
        'retries': 10,
    }

    if mode == "mp4":
        print("\nChoose video quality:")
        print("1. 360p\n2. 480p\n3. 720p\n4. 1080p\n5. Best available")
        q = input("Enter choice (1–5): ").strip()

        quality_map = {
            "1": "bestvideo[height<=360]+bestaudio/best",
            "2": "bestvideo[height<=480]+bestaudio/best",
            "3": "bestvideo[height<=720]+bestaudio/best",
            "4": "bestvideo[height<=1080]+bestaudio/best",
            "5": "bestvideo+bestaudio/best"
        }
        base_opts.update({
            'format': quality_map.get(q, 'bestvideo+bestaudio/best'),
            'merge_output_format': 'mp4',
        })

    elif mode == "mp3":
        print("\nChoose audio quality:")
        print("1. 128 kbps\n2. 192 kbps\n3. 320 kbps")
        q = input("Enter choice (1–3): ").strip()

        bitrate = {"1": "128", "2": "192", "3": "320"}.get(q, "192")

        base_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': bitrate,
            }],
        })

    else:
        print("Invalid choice! Choose mp3 or mp4.")
        return

    print("\n🚀 Download starting...\n")

    try:
        with yt_dlp.YoutubeDL(base_opts) as ydl:
            ydl.download([url])
        print(f"\n✅ Done! Saved in '{out_dir}'\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        print("💡 Try updating yt-dlp using 'pip install -U yt-dlp'")
        print("💡 Or use '--cookies-from-browser chrome' if the video is restricted.")

if __name__ == "__main__":
    download_youtube()
