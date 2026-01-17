import whisper

model = whisper.load_model("base")  # tiny | base | small | medium | large
result = model.transcribe("rr.m4a")

with open("transcript.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])

print("Transcription complete! Saved as transcript.txt")
