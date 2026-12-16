# daily-ml

one ml tip a day while i prep for ioai. a bot adds a new one every night at 10 pm (ph time).

tips are in `tips.json`, the full history is in `log/`.

## today's tip

<!-- today:start -->
**Day 8** · Dec 16, 2026

### Time series need time-ordered splits

When data has a time order, train on the past and validate on the future. A random shuffle lets the model peek at future information, so use something like TimeSeriesSplit instead.
<!-- today:end -->
