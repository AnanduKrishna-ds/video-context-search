import os 
from groq import Groq
from dotenv import load_dotenv
load_dotenv()

def answer_generate(user_querry:str, results: list):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    results=" ".join([res['text'] for res in results])
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
        {"role": "system", "content": "You are a helpful assistant"},
        {"role": "user", "content": f"Here is some context from a video transcript: {results}\n\nThe user asked: {user_querry}\n\nExplain what is happening in the video at this moment in plain English."}
        ]
        )

    answer = response.choices[0].message.content

    return answer