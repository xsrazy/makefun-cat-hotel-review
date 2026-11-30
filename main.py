"""Cat Hotel Review: One Line, No Mercy.

Writes one line to entry.txt: the funniest one-line hotel review a cat
would leave for its human, rating the food, the bed, the staff and the
service, with the joke inside that one line.

Candidate selection (head to head, judged on the brief: real hotel
review format first, humour hardest, freshness, unmistakable cat voice,
economy; cliches banned: knocked glass, 3am feeding, cardboard box):

1. "Food arrived late, bed was already mine, staff applauded my 4am
   zoomies, five stars, would shed here again." (107 chars)
   LOSES: "4am zoomies" is the banned 3am feeding family, and "would
   shed here again" is a weak closer. Funny but familiar.

2. "Room service brought kibble at dawn, the bed had a warm human in
   it, concierge opened doors on demand, five stars." (114 chars)
   LOSES: "warm human in the bed" is a decent image, but "kibble at
   dawn" drifts back toward the 3am feeding cliche and the line has no
   real punch at the end, it just stops.

3. "The staff kept the heating on, the bed was a sunbeam, dinner was
   served on the floor like royalty, five stars, returning." (121 chars)
   LOSES: pleasant, but it reads like a compliment, not a joke. "Like
   royalty" is generic cat copy and "returning" is a flat ending.

4. "Check-in was a carrier, checkout never came, the minibar was a
   tuna tin, the staff worshipped me, five stars." (109 chars)
   LOSES: "staff worshipped me" is the most tired cat trope there is,
   and the line lists images without a punchline that lands.

5. "Five stars: the bed was pre-warmed, the staff answered every
   meow, breakfast arrived in a bowl, checkout is never." (114 chars)
   LOSES: solid structure and a good closer, but "answered every meow"
   and "breakfast in a bowl" are generic; nothing here surprises.

6. "Concierge fetched my toy from under the sofa, room service was
   tuna, bed pre-warmed, five stars, never checking out." (116 chars)
   WINNER: every word works. The concierge fetching a toy from under
   the sofa is a specific, surprising, unmistakably feline complaint
   (the human as hotel staff), food and bed are rated in the same
   breath, and "never checking out" closes like a real review with a
   punch. Fresh angle, tight, cat voice throughout.

7. "Five stars. The bed was pre-warmed, room service was tuna, and
   the concierge fetched my toy from under the sofa." (112 chars)
   LOSES to 6: same best image, but it ends on the sofa instead of a
   punchline, and leading with "Five stars." spends the rating before
   the joke earns it. 6 keeps the rating mid-line and closes on the
   laugh.

8. "Five stars: bed pre-warmed, room service tuna, staff fetched my
   toy from under the sofa, checkout refused." (106 chars)
   LOSES to 6: the telegram style saves 10 chars but reads like a
   list, and "checkout refused" is weaker than "never checking out".

Winner: candidate 6.

Revision note (coordinator, after the builder's first draft): the
draft validated the line but never checked for stray leading or
trailing whitespace, so a copy-paste slip could have shipped a padded
line; validate() now rejects that too. The winning line itself is
unchanged: the revision only hardens the gate around it.
"""

import os
import stat

LINE = (
    "Concierge fetched my toy from under the sofa, room service was "
    "tuna, bed pre-warmed, five stars, never checking out."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "\u2014" in line:
        raise ValueError("entry must not contain an em dash")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry must be 1-159 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("verification failed: file content differs from LINE")
    validate(written)
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        raise ValueError(f"verification failed: mode is {oct(mode)}")


if __name__ == "__main__":
    main()
