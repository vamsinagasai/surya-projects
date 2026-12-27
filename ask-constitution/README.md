# Ask the Constitution

![A question about caste and hotels, answered with Article 15](../docs/ask-constitution.png)

Ask in everyday words, get the Article, word for word. Nothing is generated, so nothing can be made up. Not legal advice.

## Results
On 42 test questions with a known Article:

| Search | First result | Top three | Top five |
|---|---|---|---|
| Matching words (BM25) | 48% | 69% | 71% |
| By meaning (MiniLM) | 64% | 83% | 88% |
| Both together | 64% | 83% | 93% |

Of 10 questions the Constitution does not answer, it turned away 7. It also turned away 1 of the 42 real ones.

## Decisions worth a look
- **Questions came before results.** `ask/questions.json` was written before the first run. One part chooses the settings, the other only scores.
- **The model runs on your device.** Passages are stored as one byte per number, so the whole index is about 1 MB. The 23 MB model loads with your first question.

## Limits
The questions were written for this project and 42 is a small number, so a few points either way mean little. English only.

Text: [raksidehigh/constitution-of-india](https://github.com/raksidehigh/constitution-of-india), an unofficial copy as on 12 December 2026. Model: all-MiniLM-L6-v2 (Apache 2.0).
