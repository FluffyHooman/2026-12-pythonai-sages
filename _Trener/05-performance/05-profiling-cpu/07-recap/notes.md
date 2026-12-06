---
url: https://python3.info/performance/profiling-cpu/recap.html
---

# Profiling Recap
* Sampling results are statistical estimates. A short-running function might not appear in the profile.
* Tracing introduces overhead. Avoid interpreting traced execution times as representative production timings.
* Wall-clock and CPU-time profiles answer different questions. A function waiting for network I/O can dominate wall-clock time while consuming almost no CPU.
* Native extensions require particular attention. Python-level tracing does not provide the same visibility into native execution as sampling with --native.
* Profilers are not benchmarking tools. Use repeated, controlled benchmarks to measure actual performance improvements.

```pycon



```

