import requests
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    #https://github.com/ollama/ollama/blob/main/docs/api.md#push-a-model
    r = requests.post(" http://127.0.0.1:11434/api/embed",json={
        "model" : "bge-m3",
        "input" : text_list
    })

    embedding = r.json()["embeddings"]
    return embedding

def inference(prompt):
    print("Thinking.........")
    r = requests.post(" http://127.0.0.1:11434/api/generate",json={
        # "model" : "deepseek-r1:8b",
        "model" : "llama3.2",
        "prompt" : prompt,
        "stream": False
    })
    
    response = r.json()
    # print(response)
    return response

df = joblib.load("embedding.joblib")

income_query = input("Ask a Question :")
question_embedding = create_embedding([income_query])[0]

similarities = cosine_similarity(np.vstack(df['embedding']), [question_embedding]).flatten()

top_results = 5
max_indx = similarities.argsort()[::-1][0:top_results]

new_df = df.loc[max_indx]

prompt = f'''I am teaching Complete machine learning course. Here are video subtitle chunks containing  start in seconds, end in seconds, the text at that time :
{new_df[["text","start","end"]].to_json(orient="records")}
--------------------------------------------------------------------
{income_query}
User asked this question related to the video chunks, you have to answer in a human way (don't mention the above format, its just for you) where and how much content is taught in which video (in which video and at what timestamp) and guide the user to go to that particular video. If user asks unrelated question, tell him that you can only answer questions related to the course
'''


with open("prompt.txt","w") as f:
    f.write(prompt)

response = inference(prompt)["response"]
print(response)

with open("response.txt","w", encoding="utf-8") as f:
    f.write(response)