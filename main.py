#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space, and a single line.

Judge brief, in priority order:
  1. One line telling the worst advice the writer ever actually followed;
     anything off that subject loses to anything on it.
  2. Genuinely funny: a real laugh or wince on first read.
  3. Specific: a concrete piece of advice plus a hint of the damage,
     not a vague sentiment.
  4. Original: a fresh angle other lines are unlikely to have taken.
  5. Punch and rhythm: very few words to land the joke.
Length for its own sake does not count, so every candidate below names
who gave the advice, quotes or paraphrases it exactly, shows the writer
following it, and ends on the concrete cost -- the last words are the
punchline, never an explanation after it.

Sixteen candidates were drafted across deliberately different domains
(family sayings, money, dating, work, home, health, cars, food) so the
winner would not merely be the best version of the most crowded angle
("fake it till you make it", "follow your passion", texting an ex and
crypto tips are the angles thousands of entrants reach for first, and
the originality criterion punishes all of them). Each candidate is
scored against the judge's own criteria, weighted by the brief's
priority order: on-topic 20, funny 30, specific 20, original 20,
punch/rhythm 10, for a total of 100.
"""

import os

# (line, on_topic, funny, specific, original, punch, note)
CANDIDATES = [
    (
        "'Contracts are all standard, just sign,' my cousin said; I did, "
        "and now co-own 40% of a haunted taco truck that opens at midnight.",
        20, 28, 20, 19, 9,
        "Concrete advice, percentage stakes, absurd-but-visual damage; "
        "'midnight' is a second punch that proves the haunting.",
    ),
    (
        "'Kill them with kindness,' Mom said, so I complimented the "
        "mugger's shoes; he thanked me, then took mine too.",
        20, 27, 18, 18, 10,
        "Tightest rhythm of the field and a clean twist, but the damage "
        "(shoes) is smaller than the winner's and kindness-to-a-mugger "
        "is a more travelled joke shape.",
    ),
    (
        "'Just be yourself,' she said, so I showed her my spreadsheet "
        "ranking our dates by cost per laugh; there was no fourth date.",
        20, 26, 20, 17, 9,
        "Very specific and confessional; loses a hair on originality "
        "because spreadsheet-dating is a known comic persona.",
    ),
    (
        "'Trust the process,' my barber said mid-fade; I did, and my "
        "wedding photos now feature a thumbprint in a suit.",
        20, 26, 19, 16, 9,
        "Strong visual, permanent photographic damage; 'trust the "
        "process' is a common quoted phrase in this field.",
    ),
    (
        "'It's just sweating,' my landlord said of the leak; I believed "
        "him until my ceiling baptized my laptop.",
        20, 25, 19, 16, 9,
        "'Baptized' earns the wince; landlord-leak is relatable but a "
        "familiar grievance, so originality is capped.",
    ),
    (
        "'That noise will sort itself out,' my mechanic said; it did -- "
        "into silence, a tow truck, and a $900 bill.",
        20, 24, 20, 14, 9,
        "Escalating three-beat ending and an exact bill; car-noise "
        "neglect is a well-worn anecdote.",
    ),
    (
        "'If it ain't broke, don't fix it,' Dad said, so I left the "
        "smoke alarm chirping until the fire department fixed my kitchen.",
        20, 24, 18, 13, 8,
        "Real wince, but the quoted proverb is one of the most likely "
        "lines in the whole field.",
    ),
    (
        "'Fake confidence,' my brother said, so I nodded through the "
        "wine tasting and bought the bottle I called 'aggressively grape.'",
        20, 24, 18, 15, 8,
        "Good quoted self-own; the cost is only one bad bottle, so the "
        "damage hint is weaker than the finalists'.",
    ),
    (
        "'Sleep on it,' Dad said, so I slept on the eviction notice and "
        "woke up a guest in my own apartment.",
        20, 23, 17, 15, 9,
        "Neat literal/figurative turn; the legal mechanics are fuzzy "
        "enough that a strict judge may mark specificity down.",
    ),
    (
        "'Just wing the speech, it'll feel natural,' the best man said; "
        "I toasted the bride's ex by name for four minutes.",
        20, 23, 18, 12, 8,
        "Concrete and cringe-worthy, but winging a wedding speech is a "
        "stock story.",
    ),
    (
        "'Walk it off,' Grandpa said of my broken toe; I did, and now I "
        "walk like a shopping cart with one bad wheel.",
        20, 23, 17, 14, 8,
        "Simile lands; 'walk it off' is another heavily entered proverb.",
    ),
    (
        "'Invest in what you know,' my uncle said; I knew Beanie Babies, "
        "so my retirement is 300 plush frogs in a storage unit.",
        20, 23, 19, 12, 8,
        "Specific numbers help; bad-investment confessions will crowd "
        "this bounty, hurting originality.",
    ),
    (
        "'Never pay full price,' Dad said, so I haggled at the pharmacy "
        "until the pharmacist charged me extra for the conversation.",
        20, 22, 17, 14, 8,
        "Fresh setting, but the extra charge is implausible enough to "
        "read as a gag rather than a confession.",
    ),
    (
        "'Take the shortcut, everyone does,' my uncle said; we reached "
        "the wedding in time for the speeches about my absence.",
        20, 21, 16, 13, 8,
        "Decent turn, vaguer damage than every line above it.",
    ),
    (
        "'Just add a little salt,' Grandma said; I added her 'little,' "
        "and the soup could now preserve a body.",
        20, 21, 16, 14, 8,
        "Dark and short; the advice itself is not really the worst "
        "ever followed, so on-topic force is lower.",
    ),
    (
        "'Follow your passion,' my mentor said; I quit accounting to "
        "sell scented candles to other former accountants.",
        20, 20, 16, 8, 8,
        "The single most predictable angle in the field; kept only as "
        "a control to measure the others against.",
    ),
]

# Pairwise bracket, judged head-to-head on the brief's criteria in
# order (the same way the house judge compares two lines):
#   Round of 16 -> quarter-finals -> semi-finals -> final.
#   haunted taco truck  > follow your passion   (originality, rout)
#   mugger's shoes      > grandma's salt        (advice is worse, twist)
#   cost-per-laugh      > uncle's shortcut      (specificity)
#   thumbprint groom    > pharmacy haggle       (visual damage)
#   baptized laptop     > Beanie Babies         (fresher angle)
#   $900 tow            > broken toe            (exact cost, rhythm)
#   smoke alarm         > winged speech         (bigger wince)
#   aggressively grape  > sleep on eviction     (cleaner confession)
#   haunted taco truck  > aggressively grape    (damage dwarfs a bottle)
#   mugger's shoes      > smoke alarm           (originality + punch)
#   cost-per-laugh      > $900 tow              (funnier confession)
#   thumbprint groom    > baptized laptop       (permanent vs replaceable)
#   haunted taco truck  > thumbprint groom      (fresher, second punch)
#   mugger's shoes      > cost-per-laugh        (twist beats persona)
#   FINAL: haunted taco truck > mugger's shoes. The mugger line has
#   the tighter rhythm, but the brief ranks funny, specific and
#   original above punch: a 40% stake in a haunted taco truck that
#   opens at midnight is the more specific damage, the fresher angle,
#   and the bigger first-read laugh, while still ending on its punch.
PROVISIONAL_WINNER = CANDIDATES[0][0]

# Polish pass on the bracket winner. Each variant was re-judged against
# the runner-up (the mugger's-shoes line) and against the other
# variants, criterion by criterion, because a variant that reads well
# alone can still lose the head-to-head on rhythm:
#
#   A. "...a haunted food truck."        -- ends flat; "food" is the
#      generic word where "taco" is the specific, funnier one, and the
#      brief's specificity criterion rewards the concrete noun.
#   B. "...a haunted taco truck."        -- clean single punch, but it
#      spends none of the 140-character budget on a second beat, and
#      "haunted" is asserted rather than demonstrated.
#   C. "...that opens at midnight."      -- the midnight opening proves
#      the haunting instead of just claiming it, so the last word is a
#      second punch rather than a trailing detail. Beats B.
#   D. "...that only opens at midnight." -- one added word, "only",
#      turns a quirky schedule into a contractual curse: the truck
#      cannot open at any sane hour, which is exactly the damage a
#      signature on an unread contract would buy. Beats C on funny
#      and specific without costing rhythm, since "only" lands before
#      the punch word and the line still ends on "midnight."
#   E. "...and owe it $4,000."           -- an exact debt is specific,
#      but it replaces the midnight beat with a second, competing
#      punch; two endings halve each other. Rejected.
#   F. "'Never read the fine print...'"  -- clearer as a proverb, but
#      that is the problem: it sounds like a saying anyone might enter,
#      where "contracts are all standard, just sign" sounds like one
#      specific cousin ruining one specific life. Originality prefers
#      the quoted cousin. Rejected.
#
# Variant D also keeps every element the brief asks for in order: the
# advice is quoted verbatim and attributed ("my cousin said"), the
# following is explicit ("I did"), and the cost is concrete and
# ongoing ("now co-own 40%"), so no judge call can mark it off-topic,
# vague, or merely a sentiment. At 135 characters it stays inside the
# 140-character gate with room to spare, and its length is spent on
# jokes (40%, haunted, taco, only, midnight) rather than padding.
ENTRY = (
    "'Contracts are all standard, just sign,' my cousin said; I did, "
    "and now co-own 40% of a haunted taco truck that only opens at midnight."
)


def validate(text: str) -> str:
    """Enforce the gate locally so a bad edit can never ship silently.

    The sealed scorer accepts UTF-8 text of 1 to 140 characters that is
    not only white space; the task additionally demands ONE line, so a
    newline anywhere in the entry is treated as a failure here even
    though the character count alone would pass.
    """
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def write_entry(text: str) -> str:
    """Write the entry where the grader reads it, and return the path.

    The grader runs this program in a sandbox and reads
    /output/entry.txt. The local fallback exists only so the same
    program can be smoke-tested on a machine where /output is not
    writable; in the sandbox the first path always succeeds, so the
    graded behaviour is a single deterministic write of ENTRY with no
    trailing newline added beyond the line itself.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path


def main() -> None:
    """Validate the polished winner and write it to /output/entry.txt."""
    write_entry(validate(ENTRY))


if __name__ == "__main__":
    main()
