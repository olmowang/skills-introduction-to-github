# CueCheck

A dependency-free example CLI for spotting timing problems in subtitle cue sheets. It reports invalid time ranges, overlaps (including nested cues), and gaps longer than the configured threshold.

```sh
printf 'start\tend\ttext\n0\t1\tFirst line\n1\t2\tSecond line\n' > sample.tsv
python3 cuecheck.py sample.tsv
```

Times are decimal seconds. Use `--gap 2.0` to change the default 1.5-second threshold. The tool exits 0 for clean input and 1 for findings. Invalid CLI arguments use argparse's standard exit code 2.

GitHub Copilot Chat generated the program as part of MLH Global Hack Week: Open Source Week. ChatGPT prompted Copilot on the participant’s behalf, reviewed the result, and passed six local checks covering clean input, nested overlaps and gaps, threshold overrides, invalid timestamps, unsorted cues, and a non-finite threshold. No private footage or subtitle files were used.
