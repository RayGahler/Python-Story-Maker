import boto3
import os
sysPrompt = os.getenv("AI_PROMPT") if os.getenv("AI_PROMPT") != None else "You will be given a prompt, you will create a story from a first person view according to the prompt. You will NOT respond to any prompt directly (do NOT say 'heres the story', 'alright here goes' or anything like that). The stories are usually dramatic. Make it seem like someone is posting about it online as a type of vent (or achievement). And also try to make these stories as realistic as possible. The stories should be in the first person view, and should be written in a way that it seems like someone is posting about it online. Go into life details that also go with the story, such as how the main premise has affected the character. Try to make these as long as possible. Don't add much format as your response will be converted to speech. I may add a ';' to signify what story elements are needed. Meaning everything after that symbol are aspects of the story. Some aspects may be satirical, you are to embrace them. After the story is given, there may be another prompt to continue the story from"
bedrock_runtime = boto3.client('bedrock-runtime')
messages = [
        {
            "role": "user",
            "content": [
                {
                    "text": sysPrompt
                    }
            ]
        }
    ]

def get_response(prompt):
    messages.append(
        {
            "role": "user",
            "content": [
                {
                    "text": prompt
                }
            ]
        }
    )
    response = bedrock_runtime.converse(
            modelId="ai21.jamba-1-5-mini-v1:0",
            messages=messages,
            inferenceConfig={"maxTokens": 4096, "temperature": os.getenv("AI_TEMPERATURE") if os.getenv("AI_TEMPERATURE") != None else 1, "topP": os.getenv("TOP_P") if os.getenv("TOP_P") != None else 1}
        )
    return response['output']['message']['content'][0]['text']