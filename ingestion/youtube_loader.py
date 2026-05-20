import yt_dlp
import os
import re 


def video_download(url_link:str):

    ydl_opts = {
    'outtmpl': 'uploaded_videos/%(title)s.%(ext)s', 
    'format': 'mp4',  
    }

    os.makedirs("uploaded_videos", exist_ok=True)
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url_link, download=True)
        file_path = ydl.prepare_filename(info)


    clean_name = re.sub(r'[^\w\s\-.]', '', os.path.basename(file_path))
    clean_name = clean_name.strip()
    clean_path = os.path.join("uploaded_videos", clean_name)

    if file_path != clean_path:
        if os.path.exists(clean_path):
            os.remove(clean_path)
        os.rename(file_path, clean_path)


    return clean_path