import sys, numpy as np, soundfile as sf, torch
from transformers import AutoProcessor, MusicgenForConditionalGeneration
torch.manual_seed(int(sys.argv[3]) if len(sys.argv)>3 else 7)
proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small")
inputs = proc(text=[sys.argv[1]], padding=True, return_tensors="pt")
tokens = int(28 * 50)
with torch.no_grad():
    audio = model.generate(**inputs, do_sample=True, guidance_scale=3.0, max_new_tokens=tokens)
sr = model.config.audio_encoder.sampling_rate
sf.write(sys.argv[2], audio[0, 0].cpu().numpy(), sr)
print("wrote", sys.argv[2], sr)
