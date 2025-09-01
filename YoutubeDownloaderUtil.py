from pytubefix import YouTube
import sys

link = ""
while link.lower() != "exit":
    link = input("Enter URL or enter 'exit': ")

    if input("Is this a video (Y/N) : ").lower() == 'y':
        streams = YouTube(link).streams

        def sortKey(x):
            if x.resolution:
                return -(int(x.resolution[:-1]))
            return 9999999999

        SortedStreams = sorted(streams.fmt_streams,key=sortKey)
        for stream in SortedStreams:
            if stream.resolution and stream.height > stream.width:
                stream.download("./in/Videos")
                continue

        SortedStreams[0].download("./in/Videos")
        continue
    else:
        x = YouTube(link).streams.get_audio_only().download("./in/Music")
