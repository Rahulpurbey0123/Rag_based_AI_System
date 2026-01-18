import os
import subprocess

files = os.listdir("video")
for file in files:
    subprocess.run(["ffmpeg","-i",f"video/{file}",f"audio/{file}.mp3"])