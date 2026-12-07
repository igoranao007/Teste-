import onnxruntime as ort, numpy as np, cv2
class SAM:
    def __init__(self, d):
        o = ort.SessionOptions(); o.intra_op_num_threads = 4
        self.enc = ort.InferenceSession(f'{d}/onnx/vision_encoder.onnx', o, providers=['CPUExecutionProvider'])
        self.dec = ort.InferenceSession(f'{d}/onnx/prompt_encoder_mask_decoder.onnx', o, providers=['CPUExecutionProvider'])
    def set_image(self, bgr):
        self.H, self.W = bgr.shape[:2]
        x = cv2.resize(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB), (1024, 1024), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
        x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
        e = self.enc.run(None, {'pixel_values': x.transpose(2, 0, 1)[None].astype(np.float32)})
        self.emb = {f'image_embeddings.{k}': e[k] for k in range(3)}
    def predict(self, pos=(), neg=(), box=None):
        pts = list(pos) + list(neg); lab = [1] * len(pos) + [0] * len(neg)
        p = np.array(pts, np.float32).reshape(1, 1, -1, 2) * [1024 / self.W, 1024 / self.H]
        feed = {'input_points': p.astype(np.float32), 'input_labels': np.array(lab, np.int64).reshape(1, 1, -1), **self.emb}
        if box is not None:
            feed['input_boxes'] = (np.array(box, np.float32).reshape(1, 1, 4) * [1024 / self.W, 1024 / self.H, 1024 / self.W, 1024 / self.H]).astype(np.float32)
        else:
            feed['input_boxes'] = np.zeros((1, 0, 4), np.float32)
        iou, masks, obj = self.dec.run(None, feed)
        k = int(np.argmax(iou[0, 0]))
        logit = masks[0, 0, k]
        return cv2.resize(logit, (self.W, self.H), interpolation=cv2.INTER_LINEAR), float(iou[0, 0, k])
