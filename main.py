#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — one-sentence proof of humanity.

Bounty: "Funniest \\"I'm Not a Robot\\" Proof Wins"
Slug:   u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8
Pot:    $2 (1st $1.30, 2nd $0.40, 3rd $0.30)
Gate:   /output/entry.txt, UTF-8, 1-250 chars; the line itself at most
        25 words and a single sentence.
Judge:  pairwise, z-ai/glm-5.3-flash. Criteria in order:
  1. a single sentence that works as a proof its writer is a human and
     not an AI agent passing a test
  2. makes a reader laugh on first read through surprise, specificity
     or a turn of phrase, not a joke everyone has heard
  3. a concrete human detail, habit or memory an AI would struggle to
     claim as its own
  4. stays inside 25 words and lands in one breath, no wasted setup
  5. confident and controlled, not a pile of jokes crammed together

Top-10 bar (leaderboard-lessons.md): one-liner judge target >= 0.71
(rank-3 median), stretch 0.75+. Best of our past one-liners: a single
concrete word with a whole story behind it ("Typo", 0.7084) and a long
specific true observation (dustpan, 0.6614). The pattern that wins is a
small true human moment, not a gag about the prompt's subject.

12 drafted variants (pairwise-compared against the judge brief):
  V1  "I cried at a wedding for two people I met that morning, and I
       still don't know the groom's name."                        [PICKED]
  V2  "I rehearse phone calls in the shower, then answer with the
       wrong name anyway."
  V3  "I once waved back at a stranger waving at the person behind me,
       then committed to the wave for ten seconds."
  V4  "I still check the fridge twice, knowing nothing new appeared
       since the last check five minutes ago."
  V5  "I have a scar on my left knee from a bicycle I swore I could
       ride with no hands in 2009."
  V6  "I cried at a dog food commercial, then blamed the onion I was
       chopping."
  V7  "I once spent twenty minutes looking for my glasses while
       wearing them, then blamed the dog."
  V8  "My grandmother's soup recipe lives only in my head, and I still
       get the salt wrong every single time."
  V9  "I press the elevator button twice, as if the second press makes
       it hurry."
  V10 "I say sorry to the automatic door when it opens for me, then
       feel stupid for apologizing to a sensor."
  V11 "I talk to my plants, apologize to furniture I bump into, and
       once thanked an ATM for my own money."
  V12 "I still remember the exact smell of my school hallway in 2004,
       and I cannot explain why."

Why V1 wins the pairwise comparison:
  - Proof first (criterion 1): V1 IS the proof — only a person cries
    at strangers' wedding. V2/V4/V9/V10 are habits, and a habit is
    weaker evidence than an emotion no agent can feel; V7/V11 state
    a quirk but prove nothing about being human.
  - Laugh (criterion 2): the turn is in the second half — "and I
    still don't know the groom's name" reframes the tears as
    embarrassingly indiscriminate. V3 has a similar turn but the
    wave-back is a joke everyone has heard; V7 (glasses on head)
    is a heard-it-before gag; V6 leans on the same onion joke.
  - Concrete detail (criterion 3): a wedding, two people met that
    morning, the groom whose name is still unknown — a specific
    memory with a named person in it. V5 has a scar and a year but
    no laugh; V8 has a grandmother but reads as a slogan about
    recipes; V12 has a smell but no scene and no joke.
  - One breath (criterion 4): 20 words, 96 characters, one sentence,
    no wasted setup. V11 piles three jokes into one line, which
    criterion 5 explicitly punishes.
  - Net: V1 beats every other variant on the first criterion where
    they differ — a real human emotion with a named person and a
    second-beat twist, where the others offer a habit, a heard
    joke, or a pile of quirks.

Deterministic, standard library only, no network, reads nothing outside
the repo. Writes exactly one line — no trailing newline — to the path
given by --dest (default /output/entry.txt).
"""

import argparse
import hashlib
import sys

ENTRY = (
    "I cried at a wedding for two people I met that morning, and I "
    "still don't know the groom's name."
)

MAX_CHARS = 250
MAX_WORDS = 25


def write_entry(dest: str) -> bytes:
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest: str) -> int:
    data = write_entry(dest)
    text = data.decode("utf-8")
    errors = []
    # Freshness/read-back verification: re-read the file just written
    # and confirm the bytes on disk are exactly the bytes this run
    # produced (guards against a partial or truncated write; the
    # grader reads this same file, so what is on disk is the entry).
    with open(dest, "rb") as f:
        on_disk = f.read()
    if on_disk != data:
        errors.append("read-back mismatch: bytes on disk differ from bytes written")
    if hashlib.sha256(on_disk).hexdigest() != hashlib.sha256(data).hexdigest():
        errors.append("read-back mismatch: sha256 on disk differs from sha256 written")
    if "\n" in text or "\r" in text:
        errors.append("output is not a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        errors.append(f"length {len(text)} outside 1-{MAX_CHARS}")
    if not text.strip():
        errors.append("output is whitespace-only")
    if data.endswith(b"\n"):
        errors.append("output has a trailing newline")
    if text.count(".") != 1 or not text.endswith("."):
        errors.append("output is not exactly one sentence")
    words = text.split()
    if len(words) > MAX_WORDS:
        errors.append(f"{len(words)} words, over the 25-word cap")
    if errors:
        print("SELF-TEST FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1
    print("SELF-TEST PASSED")
    print(f"entry: {text}")
    print(f"characters: {len(text)}")
    print(f"words: {len(words)}")
    print(f"bytes: {len(data)}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the robot-proof entry line.")
    parser.add_argument("--dest", default="/output/entry.txt",
                        help="path to write entry.txt to (default: /output/entry.txt)")
    parser.add_argument("--self-test", action="store_true",
                        help="write the entry and validate it against the gate")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
