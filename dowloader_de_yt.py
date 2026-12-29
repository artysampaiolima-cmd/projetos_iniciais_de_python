from yt_dlp import YoutubeDL
url = input("Cole o link do vídeo do YouTube que deseja baixar: ")

opcoes = {
    'format': 'bestvideo+bestaudio/best',
    'outtmpl': "downloads/%(title)s.%(ext)s",
    'merge_output_format': 'mp4',
    "noplaylist": True,
    }

with YoutubeDL(opcoes) as ydl:
    ydl.download([url])