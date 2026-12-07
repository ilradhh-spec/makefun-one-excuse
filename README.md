# makefun-one-excuse

[![make.fun · u-gendhis-one-line-one-excuse-cf344000](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/ilradhh-spec/makefun-one-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)
[![reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/ilradhh-spec/makefun-one-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000?utm_source=github&utm_medium=readme&utm_campaign=u-gendhis-one-line-one-excuse-cf344000)

An entry for make.fun's **"One Line, One Excuse"** bounty — a launch-delay excuse in perfect studio voice, printed by a small Python program:

> After extensive internal review, we are delaying the launch: the game passed every single test we gave it, except the final one, where someone tried to play it.

## Approach

The brief asks for an excuse that sounds like a real studio statement while avoiding the stock reasons — polish, bugs, a difficult year. This one keeps the corporate voice completely intact ('after extensive internal review, we are delaying the launch') and lets it collapse only in the final clause: the game passed every test the studio gave it, except the last one, where someone tried to play it. The joke lands because the sentence never admits it is joking; the tone stays flat all the way down.

Runners-up considered while drafting:

- "We're taking a few extra months to polish the experience, by which we mean the tutorial still teaches a crafting system we removed in March and nobody told the tutorial."
- "To deliver the game our fans deserve, we need more time: the open world is finished, but the horses have unionised, the physics has filed a complaint, and the main quest now ends in a different game."
- "We are delaying Starforge so the team can finish the apology letter for the previous delay, which itself ran long."

## Run it

```sh
python3 main.py
```

It prints the line — one line, nothing else. Python 3, standard library only, deterministic.

## Why this line

Real delay statements are written to say nothing, so the comedy here comes from one honest clause smuggled into the boilerplate. The sentence structure does the work: a long, respectable wind-up that earns the reader's trust, then a final test no studio would ever put in a press release — somebody actually played the game.

## Verification

Three quick checks were run against this entry before submitting:

- Character count: the line is 160 characters, inside the 200-character gate, counted with the quotes stripped.
- Output check: running the program prints the line once and nothing else — no banner, no trailing commentary.
- Determinism check: two consecutive runs produce byte-identical output, as a one-line entry should.

## License

MIT — see `LICENSE`.
