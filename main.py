"""One-Star Earth: An Alien's Verdict — make.fun entry.

Entry (100 characters, two sentences):

    The hotel's complimentary breakfast was a single grape, guarded by a man
    with a clipboard. One star.

REVISER MOCK-JUDGE (UJI) — the builder's line was re-judged honestly and
six fresh reviser candidates were scored 0-5 against the judge's five
criteria, most important first:
  C1  a one-star review of Earth from a disappointed alien tourist's
      point of view
  C2  the complaint comes from a visitor's fresh eyes, treating human
      life as odd hotel amenities, customs or transport, not generic
      grumbling
  C3  lands one specific, vivid grievance a traveller would actually
      log, not a vague insult
  C4  funny through understatement or deadpan delivery, not shouting,
      exclamation marks or stacked insults
  C5  stays within two sentences and closes on a verdict a real review
      site would publish

  #  Candidate (short form)                                  C1 C2 C3 C4 C5  Tot
  0  BUILDER'S LINE (incumbent): ocean-view hotel charged extra    5  5  3  5  3   21
     for the window; minibar held one nut and a bill. Reason:
     C3 = 3 — it carries TWO grievances (window charge AND
     minibar), though the brief wants one specific grievance.
     C5 = 3 — "One star" sits mid-text and the entry actually
     closes on the minibar bill, not on the verdict.
  1  The hotel's complimentary breakfast was a single grape,     5  5  5  5  5   25
     guarded by a man with a clipboard. One star. Reason: one
     grievance (the "complimentary" breakfast), one scene, pure
     hotel framing; "complimentary" does ironic deadpan work and
     the grape-plus-clipboard image is vivid enough to remember
     after one read. Closes on the verdict.
  2  The room advertised an ocean view, then charged extra       5  5  5  5  5   25
     for the window. One star. Reason: the builder's window idea
     distilled to one grievance with a proper verdict close.
     Tied with #1; #1 wins the tie on vividness — the single
     grape guarded by a clipboard man is the more specific,
     more memorable image.
  3  The concierge recommended the sunset, then charged me to    5  5  4  5  5   24
     watch it from the roof. One star. Reason: same "charged
     extra" family as #2, but the sunset-as-amenity is a touch
     less concrete than a window or a grape, so C3 drops.
  4  The tour bus stopped at a gift shop, a second gift shop,    5  5  4  5  5   24
     and then the car park. One star. Reason: good fresh-eyes
     transport framing, but the grievance is a familiar tourist
     complaint, so C3 drops.
  5  Check-in required my star sign, my blood type, and a       5  4  4  5  5   23
     signature in triplicate. One star. Reason: funny, but the
     star-sign pun is a joke about the alien rather than a
     traveller's logged grievance, so C2 and C3 drop.
  6  Room service took four hours to deliver a sandwich I was    5  5  4  4  5   23
     expected to assemble myself. One star. Reason: specific and
     in-character, but reads a touch bitter rather than deadpan,
     so C3 and C4 drop.

WINNER: candidate 1 (25/25), REPLACING the builder's line (21/25). It
fixes both of the incumbent's real weaknesses: exactly ONE grievance
(the complimentary breakfast) instead of two, and it CLOSES on the
verdict "One star." instead of burying the verdict mid-text. It avoids
the rivals' used ideas (gravity, the two-tap shower, oxygen at
altitude, the kettle) and is an original composition, not a rival's
line and not a common cliche.

Competition: u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1
Gate: UTF-8 text, 1-250 characters, not only whitespace, at most two
sentences.
"""

import os

ENTRY = (
    "The hotel's complimentary breakfast was a single grape, guarded by a man "
    "with a clipboard. One star."
)

MAX_CHARS = 250


def main() -> None:
    text = ENTRY

    # Self-checks: the gate, plus the two-sentence discipline.
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text.strip(), "entry must be a single block of text"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.count(".") == 2, "entry must be exactly two sentences"
    assert text.strip().endswith("."), "entry must end with a full stop"
    assert "!" not in text, "entry must stay deadpan, no exclamation marks"
    assert "One star" in text, "entry must close on its one-star verdict"

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    # Verify the round-trip: what was written is exactly what we ship.
    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip verification failed"

    print(f"Wrote {len(written)} characters ({len(written.split())} words) "
          f"to {output_path}")
    print(written)


if __name__ == "__main__":
    main()
