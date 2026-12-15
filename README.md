# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 7** · Dec 15, 2026

### Group-aware splits

If several rows come from the same patient, user or image source, keep each group entirely in one split. GroupKFold does this; a random split lets the model memorize the group instead of learning the task.
<!-- today:end -->
