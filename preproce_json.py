import os
import json
import requests
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import joblib

def create_embedding(text_list):
    r = requests.post("http://127.0.0.1:11434/api/embed",json={
        "model" : "bge-m3",
        "input" : "text_list"
    })

    embedding = r.json()["embeddings"]
    return embedding

jsons = os.listdir("newjsons")
my_dic = []
chunk_id = 0

for json_file in jsons:
    with open(f"jsons/{json_file}") as f:
        contain = json.load(f)
    print(f"creating embedding for {json_file}")
    embedding = create_embedding([c['text'] for c in contain['chunks']])

for i, chunk in enumerate(contain["chunks"]):
    if i >= len(embedding):
        print(f"Warning: Embedding for chunk {i} is missing. Skipping...")
        continue
    chunk["chunk_id"] = chunk_id
    chunk["embedding"] = embedding[i]
    chunk_id += 1
    my_dic.append(chunk)

df = pd.DataFrame.from_records(my_dic)
joblib.dump(df,'embedding.joblib')