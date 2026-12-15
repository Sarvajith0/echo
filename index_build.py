import numpy as np, pandas as pd, torch, librosa, psycopg
from pgvector.psycopg import register_vector
from tqdm import tqdm
from transformers import ClapModel, ClapProcessor

MODEL_NAME = "laion/clap-htsat-unfused"
FMA_DIR = "data/fma_small"
N_TRACKS = 2000   # test with 50 first, then 2000, then 5000

def to_tensor(out):
    return out if isinstance(out, torch.Tensor) else out.pooler_output

def clean(x):
    # turn pandas NaN into None so the database stores NULL
    return None if pd.isna(x) else str(x)

# 1. Metadata (tracks.csv has a two-row header)
t = pd.read_csv("data/fma_metadata/tracks.csv", index_col=0, header=[0, 1])
t = t[t[("set", "subset")] == "small"]
t = t.sample(N_TRACKS, random_state=42)

# 2. Model and database
model = ClapModel.from_pretrained(MODEL_NAME).eval()
proc = ClapProcessor.from_pretrained(MODEL_NAME)
conn = psycopg.connect("postgresql://echo:echo@localhost:5432/echo", autocommit=True)
register_vector(conn)
done = {r[0] for r in conn.execute("SELECT id FROM tracks")}

def audio_path(tid):
    s = f"{tid:06d}"
    return f"{FMA_DIR}/{s[:3]}/{s}.mp3"

def audio_inputs(y):
    try:
        return proc(audio=y, sampling_rate=48000, return_tensors="pt")
    except TypeError:
        return proc(audios=y, sampling_rate=48000, return_tensors="pt")

# 3. Embed each track
for tid, row in tqdm(t.iterrows(), total=len(t)):
    if tid in done:
        continue
    try:
        y, _ = librosa.load(audio_path(tid), sr=48000, mono=True)
        mid = len(y) // 2
        y = y[max(0, mid - 240000): mid + 240000]   # middle 10 seconds
        with torch.no_grad():
            e = to_tensor(model.get_audio_features(**audio_inputs(y)))[0].numpy()
        assert e.shape == (512,), f"bad shape {e.shape}"
        e = e / np.linalg.norm(e)
        conn.execute(
            "INSERT INTO tracks VALUES (%s,%s,%s,%s,%s,%s)",
            (int(tid), clean(row[("track", "title")]), clean(row[("artist", "name")]),
             clean(row[("track", "genre_top")]), MODEL_NAME, e),
        )
    except Exception as ex:
        print("skipped", tid, ex)