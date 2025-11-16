import whisper
from pathlib import Path
from data import Transcript, Segment
from savejson import save
import time 

start = time.perf_counter()

if whisper.torch.cuda.is_available():
    print("cuda") 
else :
    print("cpu")
model = whisper.load_model("turbo")
result = model.transcribe(str("data/input/1.wav"), language=None, fp16=False)

segments = [
    Segment(start=s["start"], end=s["end"], text=s["text"].strip())
            for s in result["segments"]
    ]
        
transcript=Transcript(segments=segments, language=result.get("language"))
save(transcript=transcript, output_dir=Path("data/output"))

end = time.perf_counter()

print(f"Время выполнения:{end - start:.6f} секунд")