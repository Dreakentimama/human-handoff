# Human Handoff

**Send hard or sensitive messages to a person, not a bot.**

Simple rules route safety, money and complaint messages to a person, most urgent first.

![Human Handoff screenshot](screenshot.png)

Left is the queue for a person, right is what a bot could answer. All messages are made up.

## How it works

```
message  ->  rules  ->  person (by priority) or bot
```

## Run it

You need Python 3 and Git.

```bash
git clone https://github.com/Dreakentimama/human-handoff.git
cd human-handoff
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens at http://localhost:8501. No API key is needed.

## Try this

1. Type a message at the top.
2. Edit `fixtures/rules.json` and reload.
3. Break it: type `I want a refnd`. The typo sends it to the bot.

## What is in the folder

| File | What it does |
|---|---|
| `router.py` | Routing and ordering |
| `app.py` | The web page |
| `fixtures/` | Sample rules and messages |

## Data format

Rule: `{"pattern", "reason", "priority"}` (1 is most urgent). Message: `{"id", "text", "failed_tries"}`.

## Run the tests

```bash
python -m unittest discover -s tests -t .
```

## Limits / What this does NOT stop

- Keyword rules miss typos, other languages and indirect wording.
- It does not notify anyone or answer anything.
- The queue is lost on restart.
- Not suitable for real emergencies.
