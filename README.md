# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 3** · Dec 11, 2026

### Fit the scaler on training data only

Compute means, standard deviations, vocabularies and other preprocessing statistics on the training split, then apply them to validation and test. Fitting them on the full dataset leaks information about the held-out data.
<!-- today:end -->
