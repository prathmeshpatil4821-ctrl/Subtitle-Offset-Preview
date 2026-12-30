# Subtitle Offset Preview

Shift both endpoints of an invented subtitle cue by a signed number of milliseconds. This text-only exercise does not read or edit videos.

**How it works:** Parse timestamps into integer milliseconds, add the same offset to both, then use division and remainders to format the shifted timestamps. The cue duration stays unchanged.

```sh
python offset.py 00:00:58.750 00:00:59.900 1500
```
Output:
```text
00:01:00.250 --> 00:01:01.400
```
No packages needed. On Windows, use `py` instead of `python` if the Python launcher is installed.
