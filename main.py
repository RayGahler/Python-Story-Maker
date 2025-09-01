from dotenv import load_dotenv,set_key
import StoryCreator
import SpeechCenter
import VideoCenter
import UploadCenter
import json
import os
import sys
import shutil

load_dotenv()

uploadInsta = os.getenv("INSTAGRAM_USERNAME") != "null"
uploadTikTok = os.getenv("TIKTOK_USERNAME") != "null"


def main():
    while 1:
        
        userPrompt = input("Enter prompt: ")
        userDetail = input("Details of story: ")
        
        userInput = userPrompt
        userInputFull = userPrompt+";"+userDetail

        if userInput.lower() == "recover":
            recoveryJson = json.loads(open("./out/temp/recovery.json", 'r').read())
            story = recoveryJson["story"]
            speechMarks = recoveryJson["speechMarks"]
            videoId = recoveryJson["videoId"]
            parts = recoveryJson["parts"]
            userInput = recoveryJson['prompt']

            VideoPath, _ = VideoCenter.overlay_text_on_video(speechMarks, parts, videoId)
            VideoCenter.make_subclips(VideoPath, 60)
            VideoCenter.makeThumbnail(userInput, videoId)

            continue

        story = StoryCreator.get_response(userInputFull)

        print("AI: " + story)
        
        speechMarks, parts = SpeechCenter.toSpeech(story)

        VideoPath, vidId = VideoCenter.overlay_text_on_video(speechMarks, parts)
        recoveryData = {
            "prompt" : userInput,
            "story": story,
            "speechMarks": speechMarks,
            "videoId": vidId,
            "parts": parts,
        }
        open("./out/temp/recovery.json", 'w').write(json.dumps(recoveryData))
        Thumbnail = VideoCenter.makeThumbnail(userInput, vidId)


        videoNames = VideoCenter.make_subclips(VideoPath, 60)

        UploadCenter.upload_with_options(videoNames, userInput, uploadInsta, uploadTikTok, youtube=False)
        # break



if __name__ == "__main__":
    
    deleteLast = int(os.getenv("DELETE_LAST"))
    videoFolders = list(os.scandir("./out/Videos"))
    videoFolders = map(VideoCenter.WhyIsScanDirLikeThis, videoFolders)
    videoFolders = list(sorted(videoFolders,key=lambda x : os.path.getmtime(x)))
    if len(videoFolders) > deleteLast:
        print("Deleting the oldest videos")
        while len(videoFolders) > deleteLast:
            shutil.rmtree(videoFolders[0])
            videoFolders.pop(0)


    
    main()


