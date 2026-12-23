"""TESTE de clonagem nova (LOCAL). Rodar numa pasta com ref/<quem>.wav (original limpo, 48 kHz) e ger/. uso: python clone_*.py <tomadas>. Vox precisa de torch 2.8."""
import torch,time,sys,soundfile as sf; torch.set_num_threads(2)
from clone_falas import *; from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('Qwen/Qwen3-TTS-12Hz-1.7B-Base',device_map='cpu',dtype=torch.bfloat16)
N=int(sys.argv[1]); print('carregou',flush=True)
for q in F:
  for id,t in F[q]:
    for i in range(N):
      t0=time.time(); torch.manual_seed(5+i)
      w,sr=m.generate_voice_clone(text=t,language='Portuguese',ref_audio=f'ref/{q}.wav',ref_text=RT[q],x_vector_only_mode=RT[q] is None)
      sf.write(f'ger/{q}_{id}_qwen_{i+1}.wav',w[0],sr); print(q,id,i+1,round(len(w[0])/sr,1),'s em',round(time.time()-t0),flush=True)
