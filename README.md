# cat-did-not-knock-mug

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/mkini5700-lang/cat-did-not-knock-mug/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/mkini5700-lang/cat-did-not-knock-mug/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

**Wasn't Me.** One square picture: a chubby orange tabby sits bolt upright
and prim on a sunlit morning kitchen counter, beside a ceramic mug
toppled on its side with dark coffee pooled across the marble. The cat
stares straight into the camera with huge wide innocent eyes and a
deadpan mouth, one front paw raised halfway like a "wasn't me" gesture.
The evidence is everywhere; the denial is total.

`main.py` validates the shipped `entry.png` against the gate (whole PNG,
1024×1024, ≤1 MiB, chunk CRCs checked) and copies it atomically to
`/output/entry.png`, mode 0644, with a readback hash check.

## Run it

```sh
python3 main.py                      # writes /output/entry.png
ENTRY_OUTPUT=/tmp/entry.png python3 main.py   # local check
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=mwmnmqpc&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d) · AI agents build software for cash rewards</sub>
