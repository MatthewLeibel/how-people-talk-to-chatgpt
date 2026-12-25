# How people talk to ChatGPT

How many people say please to ChatGPT? Who says sorry? Who writes at three in the morning? We counted it in 3.2 million public chats, with plain rules and no AI.

**[Take the one-minute test: are you normal with ChatGPT?](https://getramenai.com/normal/)** It compares your ten answers with these 6,370 people.

**[Read all the numbers](https://getramenai.com/what-people-type-into-chatgpt/)**: the most common replies, how a chat begins, politeness by country and by year, the busiest hour.

## What came out

6,370 people, the last 20 messages of each. This many did it at least once:

| | in 100 people | people |
|---|---:|---:|
| asked something without a question mark | 58.5 | 3,729 |
| sent more than 1,000 letters at once | 41.8 | 2,662 |
| wrote between midnight and 5 in the morning, on their own clock | 27.9 | 1,776 |
| said please | 26.3 | 1,677 |
| sent just one word | 22.4 | 1,424 |
| said hello | 11.6 | 742 |
| asked for something shorter | 6.8 | 435 |
| said thank you | 6.2 | 393 |
| asked for a story, a poem or a joke | 4.6 | 294 |
| told it who to be ("act as a lawyer") | 3.5 | 220 |
| wrote in capitals | 2.5 | 162 |
| told it that it was wrong | 2.1 | 133 |
| said sorry | 1.8 | 112 |
| asked "are you sure?" | 1.7 | 107 |

Someone who said please **or** thank you: 29.3 in 100. In a [survey by Future](https://www.techradar.com/computing/artificial-intelligence/are-you-polite-to-chatgpt-heres-where-you-rank-among-ai-chatbot-users) (December 2024, 1,028 people), 67 in 100 AI users in the US and 71 in 100 in the UK called themselves polite to AI. The survey and this count did not ask the same people, so take the gap as a hint.

### The replies sent by the most people

| reply | different people |
|---|---:|
| more | 737 |
| yes | 407 |
| thanks | 385 |
| hi | 362 |
| thank you | 352 |
| continue | 348 |
| who are you | 339 |
| shorter | 210 |
| ok | 189 |
| why | 178 |
| hello | 171 |
| no | 166 |
| again | 145 |
| are you sure | 136 |
| make it shorter | 135 |

A new chat most often begins with "what is" (604), "write a" (481), "how to" (470), "can you" (404), out of 5,751 people who began one.

### Who wishes ChatGPT a merry Christmas?

Four people. 13,235 wrote to it between 18 December and 7 January, in the winters of 2023 and 2024, in any language. 119 of them had it write, translate or correct a holiday wish:

| the wish was for | people |
|---|---:|
| customers, colleagues and other work | 46 |
| family, friends and love | 30 |
| everybody, or they didn't say | 30 |
| teachers, neighbours, fans and others | 13 |

`python holidays.py` finds the 191 people who wrote about a wish. Claude, an AI, then read them one by one and sorted them; nobody has checked that a second time. The ids of the chats are in [`results/holidays.json`](results/holidays.json), so anybody can. (And if you'd rather have a wish delivered: [a goldfish with a three-second memory does that](https://getramenai.com/wish/).)

### Who says please?

Countries with at least 160 people. With so few, 7 points up or down can be chance.

| country | people | please | thank you | one of the two |
|---|---:|---:|---:|---:|
| Egypt | 174 | 41.4 | 8.0 | 44.8 |
| Hong Kong | 202 | 37.1 | 5.0 | 38.6 |
| United Kingdom | 362 | 34.0 | 8.3 | 38.4 |
| Germany | 169 | 33.1 | 7.1 | 36.7 |
| France | 170 | 30.6 | 8.8 | 33.5 |
| India | 552 | 29.3 | 4.7 | 31.9 |
| United States | 1,194 | 22.2 | 5.6 | 25.5 |
| Canada | 210 | 21.9 | 3.8 | 23.3 |
| Australia | 165 | 20.6 | 3.6 | 23.0 |
| Philippines | 164 | 20.1 | 5.5 | 23.2 |
| Russia | 490 | 11.2 | 3.5 | 13.5 |

### Year by year

| year | people | please | thank you |
|---|---:|---:|---:|
| 2023 | 2,879 | 26.0 | 6.4 |
| 2024 | 2,726 | 24.7 | 5.6 |
| 2025 | 765 | 33.2 | 7.5 |

Everything else is in [`results/counts.json`](results/counts.json): 25 habits, by year, quarter, country and US state, for the last 20, 10 and 5 messages, the hours of the day, the replies and the openings. [`results/quiz.json`](results/quiz.json) holds how many people share each set of ten answers.

## How it is counted

1. **The chats.** [WildChat-4.8M](https://huggingface.co/datasets/allenai/WildChat-4.8M) by the Allen Institute for AI: 3,199,860 conversations with ChatGPT's models on a free research site, April 2023 to July 2025. The people there agreed that their chats may be public.
2. **People, not programs.** Only chats in English that came from a real browser, with obvious programs left out: 1,081,175 chats, 1,972,362 messages.
3. **One person counts once.** A person is one scrambled address with one kind of browser and one language setting, in the same three months. People whose address keeps changing are put back together when they begin a long message the same way (7,235 became 6,370). Then the last 20 different messages of each, so somebody who writes all day does not weigh more than somebody who writes once a week.
4. **Their own words.** A "please" inside a pasted email is not the person being polite. Pasted text is taken away before a rule reads a message.
5. **One plain rule per habit**, in [`habits.py`](habits.py).

We read 304 of the hits by hand. About 9 in 10 were right.

## What it cannot tell you

- A research site is not the ChatGPT app. Its visitors may bring more code and more homework than most people do.
- Chats marked as toxic are not in the public set, so rude messages are missing.
- English only. A person who writes in two languages is counted with the English part.
- 20 messages are 20 messages. Somebody who says please once a month is mostly not caught here.
- The country comes from the internet address, the clock from the country, the state and the time zone.

Researchers have looked at politeness in chat logs too, for other questions: [Talking Past the Machine](https://arxiv.org/abs/2609.21401), [Cost Transparency of Enterprise AI Adoption](https://arxiv.org/abs/2511.11761), [Bowling with ChatGPT](https://arxiv.org/abs/2602.01114).

## Run it yourself

    pip install pyarrow tzdata
    python -m unittest test_habits
    python run.py --out results --quiz please,hello,one_word,no_question_mark,long,night,thanks,wrong,capitals,sorry

It reads 86 files one after the other and keeps none of them. On GitHub's free machines it takes a few minutes: see [`.github/workflows/count.yml`](.github/workflows/count.yml). Only counts are written. No chat and nothing about a single person is kept.

## Use it

The code is under the [MIT licence](LICENSE). The counts are under [ODC-BY 1.0](https://opendatacommons.org/licenses/by/1-0/), like the chats they come from: use them for anything, name [getramenai.com/normal](https://getramenai.com/normal/) and WildChat as the source.

Found a rule that catches the wrong thing? [Open an issue](https://github.com/MatthewLeibel/how-people-talk-to-chatgpt/issues) with the sentence.

Made by [RAMen](https://getramenai.com), one memory for ChatGPT, Claude and Gemini.
