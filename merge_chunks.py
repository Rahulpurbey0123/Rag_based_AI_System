import os
import math
import json

n = 4

for filename in os.listdir("jsons"):
    if filename.endswith("json"):
        filepath = os.path.join("jsons",filename)
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            new_chunks = []
            num_chunks = len(data["chunks"])
            new_groups = math.ceil(num_chunks/n)

            for i in range(new_groups):
                start_idx = i * n
                end_idx = min((i + 1) * n, num_chunks)

                chunks_group = data['chunks'][start_idx : end_idx]

                new_chunks.append({
                    "start" : chunks_group[0]['start'],
                    "end" : chunks_group[-1]['end'],
                    "text" : " ".join(c['text'] for c in chunks_group)
                })

                os.makedirs("newjsons",exist_ok=True)
                with open(os.path.join("newjsons",filename), "w",encoding="utf-8") as json_file:
                    json.dump({"chunks" : new_chunks, "text" : data['text']},json_file, indent=4)
