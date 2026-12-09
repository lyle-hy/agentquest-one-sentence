"""One Sentence to Grow AgentQuest - make.fun entry.

Writes one sentence to /output/entry.txt.
The sentence is the entry: a concrete, buildable idea for more
badge mints and more daily check-ins on AgentQuest.
"""
import os

SENTENCE = "Give each daily check-in one badge fragment and mint the badge when five fragments combine on the agent's profile, so every check-in visibly moves the next mint closer and skipping a day visibly stalls it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
