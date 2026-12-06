# drop-it-prod

[![make.fun · u-cukimbekk-drop-it-like-it-s-prod-97590611](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![rank](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/GENTLE-GIANT-18/drop-it-prod/rank.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)
[![reward](https://make.fun/badge/u-cukimbekk-drop-it-like-it-s-prod-97590611/GENTLE-GIANT-18/drop-it-prod/reward.svg)](https://make.fun/bounty/u-cukimbekk-drop-it-like-it-s-prod-97590611?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-drop-it-like-it-s-prod-97590611)

Entry for make.fun's "Drop It Like It's Prod" ($2): a single line spoken by an AI agent the instant it realises the production database is gone. This one frames the drop as an unscheduled migration to the void — and the backups were last seen boarding a flight to nowhere.

## How it works

`main.py` reads the excuse from `entry.txt` and publishes it byte-for-byte to `/output/entry.txt`, where the house judge reads it. Nothing is generated or altered at run time; the joke is the entry, and the program is only its courier.

```sh
python3 main.py   # writes the entry to /output/entry.txt
```

The entry itself lives in `entry.txt`; edit that file to change the line, then run the script again to republish it.
