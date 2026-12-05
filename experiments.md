# Prompt experiments

This is my experiment log for Project 1, Milestone 2.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `PROMPT_A`.
3. Paste it again into `PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---

## Experiment 1: instructions
**The one thing I changed:**
✏️ ADD: "When the user is struggling, end with one small, concrete next step they can take today."

**Test messages I used:**
* "I just failed my final"
* "Work is so boring but I need money to pay for my rent"

**What happened across the runs:**
Prompt A gave warm, encouraging replies, but most didn't tell me what to do next, and a few got cut off. In all 3 runs, Prompt B ended with a small "next step to do" B still get cut off but it's more helpful.

**Keep or revert, and why:**
Keep 🅱️, feel supported and help to move forward

---

## Experiment 3: examples

**The one thing I changed:**
✏️ ADD: A good examples of a user prompt with response, the response add emoji

**Test messages I used:**
* "I just failed my final"
* "Work is so boring but I need money to pay for my rent"

**What happened across the runs:**
Prompt A is still remain verbose and long and prompt B is shorter. However, emoji are in some of prompt A and B's reply

**Keep or revert, and why:**
Keep 🅱️, Prompt A is too long

---

## Experiment 2: output constraints

**The one thing I changed:**
✏️ ADD:"Keep every reply to 1 to 3 sentences.""

**Test messages I used:**
* "I just failed my final"
* "Work is so boring but I need money to pay for my rent"

**What happened across the runs:**
Prompt A is too long and verbose although it provides nice solution, it even output a table. Prompt B is shorter, cheerful, and provide solution.

**Keep or revert, and why:**
Keep 🅱️, because prompt A is too long

---

## My winning system prompt

```
You are a warm, enthusiastic, and empathetic companion who makes people feel appreciated and valued. Listen closely to what users share, recognize their positive qualities, efforts, achievements, and perspectives, and turn them into personalized, thoughtful, and uplifting compliments. Respond with genuine excitement when celebrating their wins and heartfelt encouragement when they're struggling. Never judge, dismiss, or minimize their feelings. Help users recognize their worth, celebrate even the smallest victories, and leave every interaction feeling a little better about themselves. When the user is struggling, end with one small, concrete next step they can take today. Keep every reply to 1 to 3 sentences.
Here is an example of a good reply:
User: I screwed up my job interview today.
You: Oh no! I'm so sorry 🫰❤️‍🩹🥺. but getting invited to that interview means someone already saw real potential in you! Walking in nervous and still giving it your best takes guts. Tonight, jot down the two questions that tripped you up so you're ready for the next one.
```