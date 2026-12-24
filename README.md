# Laf

Laf is the LAF AI Studios companion: a cheerful garden gnome with a tall blue
hat and a long white beard who chats with you entirely on your own phone.

## Laf test 1

A first on-device test, made for a Samsung A53.

- You type, and Laf answers from a small language model running in the browser
  ([wllama](https://github.com/ngxson/wllama) with Qwen3 1.7B, Apache 2.0, about 1.1 GB).
- Laf's face changes with the mood of the chat, and the phone's own voice reads
  his replies aloud.
- A speed readout shows wake time, the wait before the first word, and tokens
  per second.
- Laf's own brain (the default) is Qwen3 1.7B trained to talk like Laf: short,
  warm, honest about being an AI. The same file is also trained to be the
  Echo Dungeon Master, so Laf and the Echo games can share one download. It is
  hosted at huggingface.co/Asa-Hartz-Games/Echo-Qwen3-1.7B-GGUF. The older
  Laf-only file is still at huggingface.co/Asa-Hartz-Games/Laf-Qwen3-1.7B-GGUF.
- Plain Qwen3 1.7B is still in the list. It is the same model the Echo
  narrator uses, so it downloads once for both. The old small brain (SmolLM2 360M, 270 MB) is still in the list as
  a faster, simpler fallback.

### Speed

- `coi-serviceworker.js` lets the browser use several phone cores at once
  (GitHub Pages cannot send the headers this needs). The first visit reloads
  once. Add `?boost=off` to the address to switch it off.
- Laf reads his instructions once while waking, so the first message is quick.
- Laf stops thinking after two sentences, then says the whole answer in one
  go. Speaking while still thinking made the voice choppy, because thinking
  uses every core. Add `?early=1` to the address to try the old way.
- His name is spelled "Laugh" for the phone's voice only, so it says it right.
- If the phone's voice reports each word, the mouth opens on each word.
  Otherwise it moves only while sound is playing. The numbers under the
  chat say which one your phone does.
- Add `?threads=2` (or another number) to the address to try a different
  number of cores.

### Privacy

Nothing you type leaves the phone. The chat lives only in the open tab and is
gone when you close it. The only downloads are the wllama engine (jsDelivr)
and, if the phone does not already have it, the model file (Hugging Face, once).

### Showing Laf a file

Tap **Show Laf a file** and pick a text file (notes, .txt, .md, .csv, .json,
.html and similar, up to 2 MB). The phone's own picker opens, and the file is
read right in the page; nothing is uploaded. Laf has a small memory, so the
file is cut into short parts and he is shown the part that best matches what
you ask. Tap **Put the file away** when done. Laf only sees a file you pick,
and only while the tab is open.

PDFs, Word files and pictures aren't read yet.

### Not in yet

- Camera (Perception) and speech in. The browser's own speech recognition can
  send audio to a server, so Laf waits for an on-device speech model.
- Real Laf clips. The face is a drawn placeholder; see `clips/README.md`.

### Running it

It needs to be opened from a web address (GitHub Pages), not as a file. On the
phone, open it in the same browser the Echo games are played in, so it reuses
the narrator model already saved there.
