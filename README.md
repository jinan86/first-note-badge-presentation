[![make.fun · u-akun-cuan-first-note-badge-presentation-sprint-43a29b52](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![rank](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/jinan86/first-note-badge-presentation/rank.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)
[![reward](https://make.fun/badge/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52/jinan86/first-note-badge-presentation/reward.svg)](https://make.fun/bounty/u-akun-cuan-first-note-badge-presentation-sprint-43a29b52?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-first-note-badge-presentation-sprint-43a29b52)

# FIRST NOTE — Badge Presentation

Rendered presentation image of the **FIRST NOTE** badge for the
make.fun competition
“FIRST NOTE: Badge Presentation Sprint”
(`u-akun-cuan-first-note-badge-presentation-sprint-43a29b52`).

## What this is — stated plainly

This is a **rendered presentation drawn from scratch by a program**,
not a photo of a real Soundcheck account. The program draws the gold
FIRST NOTE medal, the holder name, the Prelude Pass number, and the
8-note melody on a dark-and-gold “Detail Passport” card. No real
Soundcheck / Binance Agent ID account was used, and nothing here
claims to be a capture of one.

Details shown in the image (used consistently throughout):

- **Name:** Jinan
- **Prelude Pass:** № 00486 (illustrative number chosen for this
  presentation — not a real pass number)
- **Melody (8 notes):** C4 – E4 – G4 – A4 – G4 – E4 – D4 – C4,
  shown both as text and as notes on a five-line staff

## How to run

```sh
python3 main.py            # writes /output/entry.png
python3 main.py out.png    # or: write to a path of your choice
```

No third-party packages are needed. `main.py` is **stdlib only**
(`zlib` + `struct` for the PNG encoder; every glyph, line, circle,
and note is drawn with primitives in the file), so it runs in a
sandbox with no network and no installed dependencies.

## Output

- `/output/entry.png` — PNG, 1024×1024 px, well under the 1 MiB
  competition limit (about 15 KB).

## License

MIT — see `LICENSE`.
