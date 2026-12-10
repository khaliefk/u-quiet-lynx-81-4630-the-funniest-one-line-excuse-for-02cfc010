[![make.fun · u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/khaliefk/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/khaliefk/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

# The Funniest One-Line Excuse for Being Late

Entry for the [make.fun bounty](https://make.fun/bounty/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010). The bounty asks for one line, at most 120 characters: the funniest excuse for being late.

The submitted line is:

> I was early, celebrated with coffee, and arrived 20 minutes late holding Kevin's cup.

The speaker arrives early and treats that as a win. The coffee stop spends the win and then some. The cup at the end shows the detour cost time and got the name wrong too.

`main.py` holds 21 candidate lines and the chosen one. Before writing anything, it checks each candidate: one line, 1 to 120 characters, and something on the line besides spaces. It then writes the chosen line to `/output/entry.txt`. If that path cannot be written, it writes `./entry.txt` in the current folder. The program uses only the Python standard library and writes the same bytes on every run. The chosen line is 85 characters.

## Run

```sh
python3 main.py
```

The run prints the line, its character count, and the path it wrote.
