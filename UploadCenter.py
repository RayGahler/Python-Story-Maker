from instagrapi import Client
from tiktok_uploader.upload import upload_video, upload_videos
from tiktok_uploader.auth import AuthBackend
from oauth2client.client import flow_from_clientsecrets
from oauth2client.file import Storage
from oauth2client.tools import argparser, run_flow
from googleapiclient.discovery import build

from dotenv import load_dotenv, set_key

import sys
import httplib2
import os
from time import sleep



def upload_to_instagram(videoPath, caption):
    if os.getenv("INSTAGRAM_USERNAME") == None or os.getenv("INSTAGRAM_USERNAME") == "Not_set":
        username = input("Enter instagram username (Enter 'N' for no): ")
        if username.lower() == 'n' or username == '' or username == ' ':
            print("Skipping instagram")
            return True
        set_key(".env", "INSTAGRAM_USERNAME", username)

    if os.getenv("INSTAGRAM_PASSWORD") == None or os.getenv("INSTAGRAM_PASSWORD") == "Not_set":
        password = input("Enter instagram password (Enter 'N' for no): ")
        if password.lower() == 'n' or password == '' or password == ' ':
            set_key(".env", "INSTAGRAM_USERNAME", "Not_set")
            print("Skipping instagram")
            return True
        set_key(".env", "INSTAGRAM_PASSWORD", password)

    insta = Client()
    username = os.getenv("INSTAGRAM_USERNAME")
    password = os.getenv("INSTAGRAM_PASSWORD")
    
    if os.path.exists("insta_settings.json"):
        insta.load_settings("insta_settings.json")
    else:
        insta.dump_settings("insta_settings.json")  # Virtual phone settings
    
    insta.login(username, password)
    
    try:
        insta.video_upload(videoPath, caption)
        print(f"Video {videoPath} uploaded successfully. Sleeping for a lil' :3c")
        sleep(60)
    except Exception as e:
        print(f"Failed to upload video {videoPath}. Error: {e}")
        # insta.video_upload(videoPath, caption)


def upload_to_tiktok(videoPath, caption):
    if os.getenv("TIKTOK_USERNAME") == None or os.getenv("TIKTOK_USERNAME") == "Not_set":
        username = input("Enter tiktok username (Enter 'N' for no): ")
        if username.lower() == 'n' or username == '' or username == ' ':
            print("Skipping TikTok")
            return True
        set_key(".env", "TIKTOK_USERNAME", username)

    if os.getenv("TIKTOK_PASSWORD") == None or os.getenv("TIKTOK_PASSWORD") == "Not_set":
        password = input("Enter TikTok password (Enter 'N' for no): ")
        if password.lower() == 'n' or password == '' or password == ' ':
            set_key(".env", "TikTok_USERNAME", "Not_set")
            print("Skipping TikTok")
            return True
        
        set_key(".env", "TIKTOK_PASSWORD", password)
    print(f"Uploading to TikTok: {videoPath} with caption: {caption}")
    upload_video(videoPath, description=caption, headless=True, username=username, password=password)


def upload_to_youtube(videoPath, title, description):
    import Youtube
    yt = Youtube.get_authenticated_service(videoPath)
    options = {
        'file': videoPath,
        'title': title,
        'description': description,
        'category': '22',  # People & Blogs
        'keywords': 'sigma, story, video',
        'privacyStatus': 'public'  # or 'private' or 'unlisted'
    }
    Youtube.initialize_upload(yt,options)

def upload_to_all(videoPaths, caption):
    tags = "#story #motivation #inspiration #fyp"
    for videoPath in videoPaths:

        try:
            if upload_to_instagram(videoPath, caption + f"\n{tags}"):
                break

        except Exception as e:
            print(f"Failed to upload {videoPath} to Instagram: {e}")

    for videoPath in videoPaths:        
        try:
            upload_to_tiktok(videoPath, caption + f"\n{tags}")
        except Exception as e:
            print(f"Failed to upload {videoPaths} to TikTok: {e}")
    for videoPath in videoPaths:
        upload_to_youtube(videoPath, caption, "This is a sigma story\n# This video was created by WStories67\n# Follow for more sigma stories\n#story #motivation #inspiration")

def upload_with_options(videoPaths, caption, instagram=False, tiktok=False, youtube=False):
    if instagram:
        for videoPath in videoPaths:
            try:
                upload_to_instagram(videoPath, caption + "\n#story #motivation #inspiration #fyp")
            except Exception as e:
                print(f"Failed to upload {videoPath} to Instagram: {e}")
    if tiktok:
        for videoPath in videoPaths:        
            try:
                upload_to_tiktok(videoPath, caption + "\n#story #motivation #inspiration #fyp")
            except Exception as e:
                print(f"Failed to upload {videoPaths} to TikTok: {e}")
    if youtube:
        for videoPath in videoPaths:
            upload_to_youtube(videoPath, caption, "This is a sigma story\n# This video was created by WStories67\n# Follow for more sigma stories\n#story #motivation #inspiration")

# orgin = ['/home/ray/Videos/output63754part1.mp4', '/home/ray/Videos/output63754part2.mp4', '/home/ray/Videos/output63754part3.mp4']
# for videoPath in orgin:
#     upload_to_youtube(videoPath, "I was bullied for being a F student, but they quickly found out that im an inventor", "This video was created by WStories67\n# Follow for more sigma stories\n#story #motivation #inspiration")
# for i in range(2,4):
#     upload_to_instagram(f"{orgin}{i}.mp4", "Instagram won't stop railing me")

