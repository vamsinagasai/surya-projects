# Four projects by Surya Prakash Mullapudi

I am a third-year B.Tech student in Artificial Intelligence at Godavari Global University, Rajahmundry, looking for an internship in AI, machine learning or data science. Reach me on [LinkedIn](https://www.linkedin.com/in/surya-prakash-mullapudi/).

| | What it does | How well it does |
|---|---|---|
| [Ankelu](telugu-digits) | Reads handwritten Telugu digits | 499 of 500 unseen digits right |
| [Godavari Watch](godavari-watch) | Forecasts river flow for 7 days from live data | 44% closer than "same as today", three days ahead |
| [Ask the Constitution](ask-constitution) | Finds the Article that answers an everyday question | Right Article in the top three for 83% of test questions, 69% with word search |
| [SIP Replay](sip-replay) | Replays a monthly investment from any month since 2013 | Same sums in SQL, Python and JavaScript |

Each one trains or prepares its data in Python, then runs in the browser with no server. A test in every project checks that the browser and Python give the same answers.

## Run one

```sh
cd godavari-watch
pip install -r requirements.txt
python -m godavari.train                       # or digits.train, ask.evaluate, sip.replay
python -m pytest tests && node --test tests/*.mjs
python -m http.server 8000 -d web              # open http://localhost:8000
```

The data downloads itself on the first run. `brand/` holds the shared look; run `node scripts/sync-brand.mjs` after changing it.

## About this code

It was written in December 2026 with the help of Claude Code, an AI coding tool. My earlier projects are the [AI Resume Reviewer](https://github.com/SuryaPrakash32143/RESUME-REVIEWER) and [House Price Prediction](https://github.com/SuryaPrakash32143/Housing-Price-Prediction).
