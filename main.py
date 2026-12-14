"""The Funniest One-Line Excuse for Being Late.

Judging criteria (pairwise, funniest + freshest wins):
  1. Instantly sendable to a boss, teacher, or friend without explanation.
  2. A twist in the second half, not a stock excuse (traffic, alarm, keys).
  3. Self-deprecating rather than blaming someone else, so it disarms.
  4. Short enough to land in one read; every word earns its place.

Eight candidates judged against those criteria:
  a. "Sorry I'm late, traffic was terrible." -- stock, zero twist. Out.
  b. "My alarm and I are currently in couples therapy." -- cute, but the
     alarm joke is well worn and it dodges responsibility.
  c. "I left on time, then remembered who I am." -- strong twist, but a
     little cryptic for a boss; needs a beat to parse.
  d. "My GPS said 'recalculating' and honestly, same." -- fresh and
     relatable, though the meme phrasing may date quickly.
  e. "I set five alarms and lost to all five in overtime." -- vivid, but
     long, and alarm jokes are a crowded field.
  f. "My bed filed a formal objection to me leaving." -- charming image,
     slightly too whimsical to actually send a teacher.
  g. "I took a shortcut that had its own side quests." -- fun for friends,
     gaming slang narrows the audience.
  h. "Sorry I'm late -- traffic was fine, I was the incident." -- inverts
     the oldest excuse in the book: the road was clear, *I* was the
     problem. Sendable to anyone, admits fault with a grin, lands fast.

Pick: (h). It beats (c) and (d) on sendability and beats the rest on
freshness; the confession-instead-of-excuse angle is the joke.

Revision: tightened the winner's punctuation (em dash, comma) so the
setup and punchline read as one breath, kept it well under the
140-character gate, and made main() create /output if needed so the
write never fails on a bare filesystem.
"""

import os

LINE = "Sorry I'm late — traffic was fine, I was the incident."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
