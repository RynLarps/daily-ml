# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 21** · Dec 29, 2026

### Dropout basics

Dropout randomly zeroes a fraction of activations during training so the network cannot rely too much on any single unit. It is turned off at evaluation time, which is why calling model.eval() matters.
<!-- today:end -->
