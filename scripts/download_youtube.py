import yt_dlp
import os

def download_video(url, output_path, video_name):
    ydl_opts = {
        'format': 'best[ext=mp4]',
        'outtmpl': os.path.join(output_path, f'{video_name}.%(ext)s'),
        'quiet': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"✓ Downloaded: {video_name}")
        return True
    except Exception as e:
        print(f"✗ Error downloading {video_name}: {e}")
        return False

# Example usage
if __name__ == "__main__":
    # List of YouTube URLs
    real_videos = [
        ("https://www.youtube.com/watch?v=EXAMPLE1", "real_001"),
        ("https://www.youtube.com/watch?v=EXAMPLE2", "real_002"),
        # Add more...
    ]
    
    output_dir = "data/raw_videos/real"
    
    for url, name in real_videos:
        download_video(url, output_dir, name)