from pytube import YouTube

def download_video(video_url, save_path='./'):
    try:
        yt = YouTube(video_url)
        print(f"Title: {yt.title}")
        print("Downloading...")
        
        # Get the highest resolution stream
        stream = yt.streams.get_highest_resolution()
        stream.download(output_path=save_path)
        
        print(f"Download completed! Video saved to: {save_path}")
    except Exception as e:
        print("An error occurred:", e)

# Example usage
if __name__ == "__main__":
    url = input("Enter YouTube video URL: ")
    download_video(url)
