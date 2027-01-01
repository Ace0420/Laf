# word timings for the song (CPU)
import json
from faster_whisper import WhisperModel
m=WhisperModel("small.en",device="cpu",compute_type="int8")
segs,_=m.transcribe("/workspace/song.mp3",word_timestamps=True,vad_filter=False,beam_size=5)
out=[]
for s in segs:
  for w in s.words: out.append([round(w.start,2),round(w.end,2),w.word.strip()])
json.dump(out,open("/workspace/words.json","w"))
print("WORDSDONE",len(out))
