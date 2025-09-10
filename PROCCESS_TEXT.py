import requests
import json
import re


#setting up ollama details
model = open("OLLAMA_MODEL").read()
prompt = f"this is a statment,'{open("UNPROCCESSED_TEXT").read()}' turn this into a question. do not say anything else. i just want you to convert this statement into a question. your reply should just be a question, not one word more. "
url = "http://localhost:11434/api/generate"
data = {
    "model": model,
    "prompt": prompt,
}

#Generating responce
response = requests.post(url, json = data, stream = True)

#Proccessing the text
def Proccess_Text():
    final_text = ""
    for line in response.iter_lines():
        if line:
            msg = json.loads(line)

        if "response" in msg:
            final_text += msg["response"]
            # print(msg["response"], end="", flush=True)
            # print(re.sub(r"<think>.*?</think>", "", final_text, flags=re.DOTALL), end="", flush=True)

        if msg.get("done"):
            final_text = re.sub(r"<think>.*?</think>", "", final_text, flags=re.DOTALL)
            with open("PROCCESSED_TEXT", "w") as f:
                f.write(final_text)

            if __name__ == "__main__":
                print(final_text)
