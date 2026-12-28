# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 20** · Dec 28, 2026

### Weight decay versus L2 in Adam

With plain SGD, weight decay and an L2 penalty are equivalent, but with adaptive optimizers like Adam they are not. AdamW applies decoupled weight decay, which usually works better than adding L2 to the loss.
<!-- today:end -->
