import cv2, numpy as np, mediapipe as mp, os
from mediapipe.tasks.python import vision, BaseOptions
from scenes import W
opt = vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=f'{W}/models/selfie_multiclass.tflite'), output_category_mask=False, output_confidence_masks=True)
seg = vision.ImageSegmenter.create_from_options(opt)
for i in range(1, 465):
    f = cv2.imread(f'{W}/frames/f{i:04d}.png')
    r = seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    c = [np.squeeze(m.numpy_view()) for m in r.confidence_masks]
    cv2.imwrite(f'{W}/seg/s{i:04d}.png', np.clip(np.dstack([c[1], c[3], c[2]]) * 255, 0, 255).astype(np.uint8))  # B hair G face R body skin
print('seg ok'); os._exit(0)
