# How people talk to ChatGPT

Counting code for one question: what do people really type into ChatGPT? Who says please, who says thank you, who tells it that it is wrong?

The chats are public: [WildChat-4.8M](https://huggingface.co/datasets/allenai/WildChat-4.8M) by the Allen Institute for AI, 3.2 million conversations with ChatGPT's models on a free research site, April 2023 to July 2025 (licence ODC-BY). No AI is used for the counting. Every habit is one plain rule in [`habits.py`](habits.py).

The results come with the first full run.

    pip install pyarrow tzdata
    python run.py --out results

Only counts are written. Nothing about a single person leaves the memory of the machine that counts.

Made by [RAMen](https://getramenai.com).
