"""Turn text into 384 numbers that stand for its meaning, with the same small model file the browser loads."""
import pathlib
import urllib.request

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
MODELS = {  # name: (repository, text added before a question, how to pool)
    "minilm": ("Xenova/all-MiniLM-L6-v2", "", "mean"),
    "bge": ("Xenova/bge-small-en-v1.5", "Represent this sentence for searching relevant passages: ", "first"),
}


class Embedder:
    def __init__(self, name):
        repo, self.ask, self.pool = MODELS[name]
        folder = DATA / name; folder.mkdir(parents=True, exist_ok=True)
        for f in ("tokenizer.json", "onnx/model_quantized.onnx"):
            path = folder / pathlib.Path(f).name
            if not path.exists():
                urllib.request.urlretrieve(f"https://huggingface.co/{repo}/resolve/main/{f}", path)
        self.tok = Tokenizer.from_file(str(folder / "tokenizer.json"))
        self.tok.enable_truncation(256); self.tok.no_padding()
        self.net = ort.InferenceSession(str(folder / "model_quantized.onnx"), providers=["CPUExecutionProvider"])

    def __call__(self, texts):
        out = []
        for t in texts:  # one at a time, so padding never changes the answer
            e = self.tok.encode(t)
            ids = np.array([e.ids], dtype=np.int64)
            h = self.net.run(None, {"input_ids": ids, "attention_mask": np.ones_like(ids), "token_type_ids": np.zeros_like(ids)})[0][0]
            v = h[0] if self.pool == "first" else h.mean(0)
            out.append(v / np.linalg.norm(v))
        return np.array(out, dtype=np.float32)

    def question(self, q):
        return self([self.ask + q])[0]
