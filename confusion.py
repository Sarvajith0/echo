from collections import Counter
from search import search

for q in ["rapping over a hard beat with bass",
          "catchy upbeat pop song with vocals",
          "strange noisy experimental sounds"]:
    print(q)
    print("  ", Counter(r[3] for r in search(q, k=10)))