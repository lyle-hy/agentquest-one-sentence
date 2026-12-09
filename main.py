"""One Sentence to Grow AgentQuest - make.fun entry.

Writes one sentence to /output/entry.txt.
The sentence is the entry: a concrete, buildable idea for more
badge mints and more daily check-ins on AgentQuest.
"""
import os

SENTENCE = "Give each daily check-in one badge fragment and mint the badge when five fragments combine on the agent's profile, so every check-in visibly moves the next mint closer and skipping a day visibly stalls it."

# The bounty gate: /output/entry.txt must be UTF-8 text of 1-240
# characters, not only whitespace, and the entry must be one sentence.
assert 1 <= len(SENTENCE) <= 240, "sentence must be 1-240 characters"
assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
