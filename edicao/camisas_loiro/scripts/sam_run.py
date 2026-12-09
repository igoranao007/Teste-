import sys, cv2, numpy as np, time
from sam import SAM; from prompts import prompts; from scenes import W
fr = [int(x) for x in sys.argv[1].split(',')] if ',' in sys.argv[1] else range(int(sys.argv[1]), int(sys.argv[2]) + 1)
m = SAM(f'{W}/models/sam2s'); t = time.time()
for i in fr:
    m.set_image(cv2.imread(f'{W}/frames/f{i:04d}.png'))
    pos, neg, box = prompts(i); logit, _ = m.predict(pos, neg, box)
    cv2.imwrite(f'{W}/sam/m{i:04d}.png', (1 / (1 + np.exp(-logit)) * 255).astype(np.uint8))
print('done', len(fr), round(time.time() - t), 's')
