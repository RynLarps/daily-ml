# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 4** · Dec 12, 2026

### Use pipelines to prevent leakage

In scikit-learn, put preprocessing and the model inside a Pipeline and pass that to cross_val_score or GridSearchCV. Then each fold fits its preprocessing on its own training part, which avoids subtle leakage.
<!-- today:end -->
