import cv2, numpy as np, json, mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from scenes import SCENES, W
opt = vision.PoseLandmarkerOptions(base_options=BaseOptions(model_asset_path=f'{W}/models/pose_heavy.task'),
        running_mode=vision.RunningMode.IMAGE, num_poses=3, min_pose_detection_confidence=0.3, min_pose_presence_confidence=0.3)
det = vision.PoseLandmarker.create_from_options(opt)
allp = {}
for i in range(1, 465):
    f = cv2.imread(f'{W}/frames/f{i:04d}.png'); H, Wd = f.shape[:2]
    r = det.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(f, cv2.COLOR_BGR2RGB)))
    allp[i] = [[[l.x * Wd, l.y * H, l.visibility] for l in p] for p in r.pose_landmarks]
head = lambda p: np.array(p)[:11, :2].mean(0)
sel = {}
for a, b, anc, mode in SCENES:
    prev = np.array(anc, float)
    for i in range(a, b + 1):
        ps = allp[i]
        if not ps: continue
        k = int(np.argmin([np.linalg.norm(head(p) - prev) for p in ps]))
        if np.linalg.norm(head(ps[k]) - prev) > 150 and i != a: continue
        sel[i] = ps[k]; prev = head(ps[k])
json.dump(sel, open(f'{W}/sel.json', 'w')); print('pose ok', len(sel))
import os; os._exit(0)
