"""TESTE de clonagem nova (LOCAL). Rodar numa pasta com ref/<quem>.wav (original limpo, 48 kHz) e ger/. uso: python clone_*.py <tomadas>. Vox precisa de torch 2.8."""
import torch,time,sys,soundfile as sf; torch.set_num_threads(2)
from clone_falas import *; from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu')
N=int(sys.argv[1]); print('carregou',flush=True)
for q in F:
  for id,t in F[q]:
    for i in range(N):
      t0=time.time(); torch.manual_seed(5+i); r=f'ref/{q}.wav'
      kw=dict(prompt_wav_path=r,prompt_text=RT[q]) if RT[q] else {}
      w=m.generate(text=t,reference_wav_path=r,**kw); sr=m.tts_model.sample_rate
      sf.write(f'ger/{q}_{id}_vox_{i+1}.wav',w,sr); print(q,id,i+1,round(len(w)/sr,1),'s em',round(time.time()-t0),flush=True)
