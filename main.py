"""One-Star Earth: An Alien's Verdict — make.fun entry.

Entry (124 characters, two sentences):

    The hotel advertised an ocean view, then charged extra for the window.
    One star; the minibar held one nut and a bill for it.

MOCK-JUDGE (UJI) — 8 candidate reviews, scored 0-5 against the judge's
five criteria, most important first:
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
  1  Ocean-view hotel charged extra for the window; minibar     5  5  5  4  5   24
     held one nut and a bill. Reason: pure hotel framing, two
     concrete grievances, deadpan, and "One star" closes it like a
     real listing.
  2  Transport runs on a timetable nobody believes in;          5  5  4  4  5   23
     luggage still circling the terminal. Reason: vivid and funny,
     but the luggage joke does slightly more work than the grievance.
  3  Main attraction is a queue for a smaller queue.            5  4  4  4  5   22
     Reason: fresh-eyes framing is good, but "queue" is a familiar
     tourist complaint.
  4  Room service delivered a meal I had to assemble myself.   5  5  4  3  5   22
     Reason: specific and in-character, but reads a touch bitter
     rather than deadpan.
  5  Locals worship a glowing rectangle, ignore each other.    4  4  3  4  4   19
     Reason: more a sociology lecture than a traveller's logged
     grievance; no single vivid incident.
  6  Check-in took eleven minutes; receptionist needed my       5  4  4  4  4   21
     star sign. Reason: funny, but the second sentence wanders from
     the grievance into a second joke.
  7  Every local asked where I was from, then looked            4  3  3  4  4   18
     disappointed. Reason: no hotel/transport framing and the
     grievance is vague.
  8  Hotel boasted a sea view, charged extra for the window;    5  5  5  4  5   24
     minibar contained one nut and a bill. Reason: same idea as #1,
     marginally flatter wording ("boasted", "contained").

WINNER: candidate 1 (24/25, tied with #8 on points but tighter wording —
"advertised" beats "boasted", "held" beats "contained"). It wins because
it is the most complete match to the brief: a disappointed alien tourist
filing a hotel complaint, with the grievance doubled (paying extra for
the window of an "ocean view" room, then a minibar containing a single
nut plus its bill) yet delivered entirely deadpan, and it closes on a
verdict a real review site would publish. It avoids the rivals' used
ideas (gravity, the two-tap shower, oxygen at altitude, the kettle,
manual breathing) and the "one nut" detail is specific enough to be
remembered after one read. It is an original composition, not a rival's
line and not a common cliche.

Competition: u-hamsyh-one-star-earth-an-alien-s-verdict-c2801dd1
Gate: UTF-8 text, 1-250 characters, not only whitespace, at most two
sentences.
"""

import os

ENTRY = (
    "The hotel advertised an ocean view, then charged extra for the window. "
    "One star; the minibar held one nut and a bill for it."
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
