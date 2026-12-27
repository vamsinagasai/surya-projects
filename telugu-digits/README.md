# Ankelu

![A Telugu four on the pad, read correctly](../docs/telugu-digits.png)

Write a Telugu digit and a small neural network reads it on your device. `python -m digits.train` takes about a minute on a laptop.

## Results
- 499 of 500 test digits right. With 400 of the lessons held back, an earlier trial got 99%.
- A plain nearest-picture search gets about 95% on the same test.
- 26,362 numbers in the network, 105 KB.

## Decisions worth a look
- **Three pictures were in both sets.** `data.py` takes them out of the lessons.
- **Your drawing is made to look like the lessons.** They are cropped tight and stretched to a square, so `web/pad.js` does the same.
- **No libraries in the browser.** `web/net.js` runs the network in about 40 lines, checked against PyTorch.

## Limits
The test comes from the same collection as the lessons, so real handwriting on a phone will do worse. It has not been measured on that. It always picks a digit, even for a scribble.

Data: [CMATERdb](https://code.google.com/archive/p/cmaterdb/) Telugu numerals. The pictures are not copied here.
