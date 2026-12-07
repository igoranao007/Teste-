import cv2,numpy as np,sys,mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
S=sys.argv[1]
opt=vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=f'{S}/models/selfie_multiclass.tflite'),output_category_mask=False,output_confidence_masks=True)
seg=vision.ImageSegmenter.create_from_options(opt)
for i in range(1,835):
    f=cv2.imread(f'{S}/frames/f{i:04d}.png')
    r=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)))
    c=[np.squeeze(m.numpy_view()) for m in r.confidence_masks]
    # B=accessories(cap), G=face skin, R=body skin
    out=np.dstack([np.clip(c[5]+c[4]+c[1],0,1),c[3],c[2]])
    cv2.imwrite(f'{S}/seg/s{i:04d}.png',np.clip(out*255,0,255).astype(np.uint8))
print('seg done')
