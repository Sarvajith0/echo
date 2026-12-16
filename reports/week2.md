# Week 2 report: text search baseline

- Index: 1,998 tracks (FMA small), CLAP laion/clap-htsat-unfused, middle 10 s per clip
- Metric: genre precision@10 on 7 hand-written queries (random baseline ≈ 12.5%)
- Average: 0.53

| Query                                         | Score |
| --------------------------------------------- | ----- |
| heavy distorted guitars and loud drums        | 0.7   |
| rapping over a hard beat with bass            | 0.2   |
| acoustic guitar and soft folk singing         | 0.5   |
| fast electronic dance music with synthesizers | 0.9   |
| catchy upbeat pop song with vocals            | 0.3   |
| calm instrumental music with no vocals        | 0.9   |
| strange noisy experimental sounds             | 0.2   |

## Observations

- Works well on sound-based descriptions (electronic, instrumental, rock).
- Struggles with genre-label queries (rap, pop, experimental).
- Errors are not random; they land on acoustically similar genres:

  - "rapping" -> mostly Electronic (4/10): hard beat and bass are matched, vocal style is not.
  - "pop" -> Hip-Hop (3/10), as both are vocal-led and beat-driven.
  - "experimental" -> Electronic (4/10) and Instrumental (3/10): noisy synthetic sound.
- Hypothesis: genre precision understates quality, since the "wrong" genres are
  often acoustically reasonable matches. Not yet verified by listening.

## Limitations

- Only 7 queries, so scores are noisy (1 song = 0.1).
- Genre labels in FMA are noisy, and "Pop" and "Experimental" are vague.
- Only the middle 10 seconds of each clip is embedded.

## Possible improvements (for later)

- Embed more than the middle 10 seconds (e.g. 3 windows, averaged).
- Add zero-shot genre/mood tags and re-rank with them.
- Use a metric that accepts neighbouring genres, or a small human-rated set.
