import os, random, shutil, psycopg

conn = psycopg.connect("postgresql://echo:echo@localhost:5432/echo")
rows = conn.execute("""
    SELECT id, title, artist, genre FROM tracks
    WHERE genre IN ('Pop','Rock','Folk','Hip-Hop','Electronic','International')
""").fetchall()

random.Random(42).shuffle(rows)       # fixed seed, so you get the same list again
os.makedirs("listen", exist_ok=True)
for tid, title, artist, genre in rows[:45]:
    s = f"{tid:06d}"
    shutil.copy(f"data/fma_small/{s[:3]}/{s}.mp3", f"listen/{s}.mp3")
    print(tid, genre, title, "-", artist)