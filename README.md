# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 5** · Dec 13, 2026

### Target leakage hides in features

A feature that is only known after the outcome happens, like 'refund issued' when predicting fraud, can make a model look perfect in testing and fail in real use. Ask for every feature whether it would be available at prediction time.
<!-- today:end -->
