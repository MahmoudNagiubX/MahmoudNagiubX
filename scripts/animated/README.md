# Animated drawings

These scripts draw every animated picture on the profile and in the project READMEs. Each picture is one SVG file with no outside parts. It has a light and a dark version, and it stays still for people who ask for reduced motion.

- `lib.py` holds the drawing helpers and the frames.
- `scenes.py` has one drawing per project.
- `build.py` holds the words, colours and timings, and writes the files.

```bash
pip install fonttools brotli pillow
REPOS=/path/to/cloned/repos python build.py out
```

It needs the [Inter](https://rsms.me/inter/) font files. Set their folder in `lib.py`. The map, car and passenger drawings use data from the project repositories, so clone those into the `REPOS` folder first.
