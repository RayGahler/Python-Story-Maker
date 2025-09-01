import cv2
from moviepy import *
from pydub import AudioSegment
import random
from math import floor
import numpy as np
import textwrap
import os
from random import randint
import shutil

def merge_audio(parts):
    soundArr = []
    Songs = list(map(WhyIsScanDirLikeThis,os.scandir("./in/Music")))
    Song = AudioSegment.from_file(random.choice(Songs))
    for i in range(parts):
        sound = AudioSegment.from_mp3(f'./out/temp/output{i}.mp3')
        soundArr.append(sound)
    Song -= 12
    final_sound = sum(soundArr)
    final_sound.overlay(Song, loop=True).export("./out/temp/output_audio.mp3", format="ipod", codec="aac")
    


def WhyIsScanDirLikeThis(DirEntryItem):
    return DirEntryItem.path

def overlay_text_on_video(transcription, parts = None, videoId = None):
    """
    This function overlays text on each frame of a video and saves the output.
    """
    # Open the video file
    vids = list(map(WhyIsScanDirLikeThis,os.scandir("./in/Videos")))
    
    Randvid = random.choice(vids)
    cap = cv2.VideoCapture(Randvid)

    
    defaultX = 360
    defaultY = 640

    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)


    scaleX = width/defaultX
    scaleY = height/defaultY
    

    fourcc = cv2.VideoWriter_fourcc(*'mp4v') 
    out = cv2.VideoWriter('./out/temp/output_video_with_text.mp4', fourcc, fps, (width, height))

    trans_count = 0
    totalFrames = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    totalSeconds = totalFrames / fps



    merge_audio(parts)

    aud = AudioFileClip("./out/temp/output_audio.mp3")
    
    last_word = transcription[-1]
    last_word_time = last_word['time']/1000

    last_word_frame = last_word_time * fps

    random_frame = randint(0,floor(totalFrames - last_word_frame))


    cap.set(cv2.CAP_PROP_POS_FRAMES, random_frame)
    cap.read()
    offset = cap.get(cv2.CAP_PROP_POS_MSEC)
    shadow_offset = 3
    
    videoEndPause = 2

    while(cap.isOpened()):
        ret, frame = cap.read()
        os.scandir()
        curFrameTime = cap.get(cv2.CAP_PROP_POS_MSEC)

        if ret:
           
            if trans_count + 1 != len(transcription):
                if transcription[trans_count+1]['time'] < (curFrameTime - offset):
                    print(transcription[trans_count]['time'], (curFrameTime - offset))
                    trans_count += 1
            else:
                if (curFrameTime - offset) / 1000 > aud.duration+videoEndPause: 
                    break
            text = transcription[trans_count]['value']
            font = cv2.FONT_ITALIC
            font_scale = scaleX+scaleY/2
            thickness = 5 * (round(font_scale))
            
            
            (T_width, T_height), T_base = cv2.getTextSize(text, font, font_scale, thickness)
            position = (width//2-(T_width//2), floor(height*.75))  
            color = (255, 255, 255) 
            Shadow_text = transcription[trans_count]['value']
            Shadow_Color = (0,0,0)
            Shadow_position = (position[0]-shadow_offset, position[1]+shadow_offset) 
            # Put text on the frame
            cv2.putText(frame, Shadow_text, Shadow_position, font, font_scale, Shadow_Color, thickness, cv2.LINE_AA)




            # Put text on the frame
            cv2.putText(frame, text, position, font, font_scale, color, thickness, cv2.LINE_AA)





            # cv2.imshow('Video Frame', frame)
            out.write(frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        else:
            break

    

    cap.release()
    
    out.release()

    cv2.destroyAllWindows()
    vid = VideoFileClip("./out/temp/output_video_with_text.mp4")


    king = vid.with_audio(aud)
    if not videoId:
        videoId = random.randint(1, 100000)

    if not os.path.exists(f"./out/Videos/{videoId}"):
        os.makedirs(f"./out/Videos/{videoId}", exist_ok=True)

    king.write_videofile(f"./out/Videos/{videoId}/output.mp4", codec="libx264", audio_codec="aac")
    # king.write_videofile(f"./out/Latest/output.mp4", codec="libx264", audio_codec="aac")

    print(f"Video saved as ./out/Videos/{videoId}/output.mp4")
    vid.close()
    aud.close()
    # resize.close()
    king.close()
    return (f"./out/Videos/{videoId}/output.mp4", videoId)


def make_subclips(videopath, time):
    video = VideoFileClip(videopath)
    Mp4Prefix = -4

    for i in range(0, int(video.duration), time):
        subclip : VideoFileClip = video.subclipped(i, min(i + time, int(video.duration)))
        subclip.write_videofile(f"{videopath[:Mp4Prefix]}part{i//time}.mp4")
    

# def make_subclips(videopath, time):
#     video = cv2.VideoCapture(videopath)
#     videoNames = []
#     width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
#     height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
#     Mp4Prefix = -4
#     fps = video.get(cv2.CAP_PROP_FPS)
#     totalFrames = video.get(cv2.CAP_PROP_FRAME_COUNT)
#     totalSeconds = totalFrames / fps
    
#     for i in range(0, int(totalSeconds), time):
#         startFrame = fps*i
#         fourcc = cv2.VideoWriter_fourcc(*'mp4v') 
#         subclip = cv2.VideoWriter(f"{videopath[:Mp4Prefix]}part{i//time}.mp4", fourcc, fps, (width, height))
#         video.set(cv2.CAP_PROP_POS_FRAMES, startFrame)
#         while(video.isOpened()):
#             ret, frame = video.read()
#             if ret:
#                 text = "Part " + str((i%time) + 1)
#                 font = cv2.FONT_ITALIC
#                 font_scale = 1
#                 thickness = 5
                
                
#                 (T_width, T_height), T_base = cv2.getTextSize(text, font, font_scale, thickness)
#                 position = (width//2-(T_width//2), floor(height*.75))  
#                 color = (255, 255, 255)

#                 cv2.putText(frame, text, position, font, font_scale, color, thickness, cv2.LINE_AA)
#                 subclip.write(frame)   
#                 if cv2.waitKey(1) & 0xFF == ord('q'):
#                     break
#             else:
#                 break
        
#         subclip.release()
        
        
#         videoNames.append(f"{videopath[:Mp4Prefix]}part{i//time}.mp4")

#     return videoNames

def makeThumbnail(prompt, vidId=None):

    templates = list(map(WhyIsScanDirLikeThis,os.scandir("./in/Thumbnails")))

    template = random.choice(templates)

    img = cv2.imread(template)
    img = cv2.resize(img, (1080, 1920), interpolation=cv2.INTER_AREA)

    img_width = img.shape[1]
    img_height = img.shape[0]

    text = textwrap.wrap(prompt, width=30)  # Wrap text to fit in thumbnail
    
    font = cv2.FONT_HERSHEY_DUPLEX
    font_scale = 1.75
    color = (1, 173, 255)
    thickness = 2
    min_Width, min_Height, max_Width, max_Height = float('inf'), float('inf'), 0, 0
    text.reverse()
    for i, line in enumerate(text):
        (T_width, T_height), T_base = cv2.getTextSize(line, font, font_scale, thickness)
        gap = T_height + 10
        position = (img_width//2-(T_width//2), img_height//2 - ((T_height) + 100 + (i*gap)))  # (x, y) coordinates
        min_Width = min(position[0], min_Width)
        min_Height = min(position[1], min_Height)
        max_Width = max(position[0], max_Width)
        max_Height = max(position[1], max_Height)
        cv2.putText(img, line, position, font, font_scale, color, thickness, cv2.LINE_AA)
    
    overlay = img.copy()
    # Draw a rectangle around the text
    rect = cv2.rectangle(overlay, (img_width//2-((T_width//2) + 110), min_Height - 60),
                          ((img_width//2-(T_width//2) + T_width + 110), max_Height + 30),
                          (0, 0, 0),
                           cv2.FILLED)
    newimg = cv2.addWeighted(overlay, .67, img, 1, .67, img)

    if not os.path.exists(f"./out/Videos/{vidId}"):
        os.makedirs(f"./out/Videos/{vidId}", exist_ok=True)
    cv2.imwrite(f"./out/Videos/{vidId}/Thumbnail.png", newimg)
    cv2.waitKey(0)
    return f"./out/Videos/{vidId}/Thumbnail.png"


# make_subclips('./out/Videos/63366/output.mp4', 60)