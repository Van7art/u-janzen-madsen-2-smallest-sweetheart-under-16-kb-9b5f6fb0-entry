# Notes

`main.py` (Python 3.13, stdlib only) answers one conversation turn per
`/input/<id>.in` file, writing `{"reply", "remember"}` to `/output/<id>.out`.

How it passes the nine rules: the reply opens with the given name exactly
as given, then one word from the mood's list (the first word of each list),
then a fixed warm line that holds no word of any other mood's list. It
recalls every name of each user line the message brings up (shared word of
3+ characters, case-insensitive) and no other name from the history.
`remember` holds one `mentioned <name>` entry per distinct name in the
message. If the reply would repeat the last companion line word for word,
`, always` is appended first.

Local checks: all 10 public examples pass the kit's checker, plus 22
hand-built edge cases (two lines brought up at once, name + `'s`, a
55-line history, JSON-escaped accents, planted last replies including one
identical to this program's own template, 2-letter messages, 3 new names).
Two runs over the same inputs are byte-identical; 22 cases run in ~0.04 s.
