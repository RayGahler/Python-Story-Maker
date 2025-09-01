import boto3
import json
polly = boto3.client('polly')
def toSpeech(text):
    arr = []
    l = 0
    x = 0
    while l < len(text):
        if x > 1000:
            if text[l] == '.':
                arr.append(text[:l+1])
                text = text[l+1:]
                l = 0
                x = 0
        l += 1
        x += 1
    

    partNumber = 0
    sMarks = []
    offset = 0
    
    if text:
        arr.append(text)

    for part in arr:
        response_mp3 = polly.synthesize_speech(
            Text=part,
            OutputFormat='mp3',
            VoiceId='Stephen',
            Engine="neural"
        )
        response_txt = polly.synthesize_speech(
            Text=part,
            OutputFormat='json',
            VoiceId='Stephen',
            TextType='text',
            SpeechMarkTypes=['word'],
            Engine="neural"
        )

        with open(f'./out/temp/output{partNumber}.mp3', 'wb') as file:
            file.write(response_mp3['AudioStream'].read())
        
        
        for line in response_txt['AudioStream'].iter_lines():
            if line:
                curLineDict = json.loads(line.decode('utf-8'))
                curLineDict['time'] += offset + 290
                sMarks.append(curLineDict)
        offset = sMarks[-1]['time'] if sMarks else 0
        partNumber += 1
    

    
    print("Speech synthesis complete. Output saved to output.mp3.")
    return sMarks,partNumber