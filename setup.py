import os
import sys
from dotenv import set_key

env_path = "./.env"

print("If you do not have an AWS account, this will not work...")
print("Please follow https://docs.aws.amazon.com/cli/v1/userguide/install-windows.html")
print("and https://docs.aws.amazon.com/cli/v1/userguide/cli-authentication-user.html")
print("Activate AWS Bedrock and AWS Polly")
print("Charges may apply")

if input("Would you still like to continue: ").lower() != 'y':
    sys.exit(0)

# Initialize .env with default values
set_key(env_path, "INSTAGRAM_USERNAME", "null")
set_key(env_path, "INSTAGRAM_PASSWORD", "null")
set_key(env_path, "TIKTOK_USERNAME", "null")
set_key(env_path, "TIKTOK_PASSWORD", "null")

if(input("Would you like to input custom settings for the ai story maker (Y/N)\t").lower()) == 'y':
    set_key("AI_TEMP", input("AI temperature (0 - .99): "))
    set_key("TOP_P", input("Top p (0 - .99): "))

    mt = input("Max tokens (1-4086): ")
    if(mt == '1'):
        print("Yes... Of course...")
    
    set_key("MAX_TOKENS", mt)
    set_key("AI_PROMPT", input("Give initial instruction for AI (tell it to make stories and other details you need) \n"))


if input("Would you like to delete videos after a certain amount (Y/N)\t").lower() == 'y':
    delete_after = input("# of videos: ")
    set_key(env_path, "DELETE_AFTER", delete_after)
else:
    set_key(env_path, "DELETE_AFTER", "9999999")

if input("Would you like to automatically upload to instagram (You could get banned for being a bot | Y/N)\t").lower() == 'y':
    insta_user = input("Username: ")
    insta_pass = input("Password: ")
    set_key(env_path, "INSTAGRAM_USERNAME", insta_user)
    set_key(env_path, "INSTAGRAM_PASSWORD", insta_pass)
else:
    set_key(env_path, "INSTAGRAM_USERNAME", "null")
    set_key(env_path, "INSTAGRAM_PASSWORD", "null")

if input("Would you like to automatically upload to Tiktok (You could get banned for being a bot | Y/N)\t").lower() == 'y':
    tiktok_user = input("Username: ")
    tiktok_pass = input("Password: ")
    set_key(env_path, "TIKTOK_USERNAME", tiktok_user)
    set_key(env_path, "TIKTOK_PASSWORD", tiktok_pass)
else:
    set_key(env_path, "TIKTOK_USERNAME", "null")
    set_key(env_path, "TIKTOK_PASSWORD", "null")

if not os.path.exists("./out"):
    os.makedirs("./out/temp")
    os.mkdir("./out/Videos")
    os.mkdir('./out/Latest')
if not os.path.exists("./in"):
    os.makedirs("./in/Thumbnails")
    os.mkdir("./in/Videos")
    os.mkdir("./in/Music")
    print("Put template videos into in/Videos, thumbnails into in/Thumbnails, and music into in/Music")
    print("You can use the youtube downloader util to download youtube videos and audios")
    print("Run: python3 ./YoutubeDownloaderUtil.py")