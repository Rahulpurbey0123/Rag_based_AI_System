import whisper
import os 
import json

model = whisper.load_model("large-v2")
audios = os.listdir("audio")

os.makedirs("jsons", exist_ok=True)

for audio in audios:
    result = model.transcribe(
        audio=f"audio/{audio}",
        language="en",
        task="translate",          
        word_timestamps=False
    )
    chunks = []
    for segment in result['segments']:
        chunks.append({"start" : segment["start"], "end" : segment["end"], "text" : segment["text"]})

    chunks_with_metadata = {'chunks': chunks, "text": result["text"]}


    with open(f"jsons/{audio}.json", "w", encoding="utf-8") as f:
        json.dump(chunks_with_metadata, f, ensure_ascii=False, indent=2)