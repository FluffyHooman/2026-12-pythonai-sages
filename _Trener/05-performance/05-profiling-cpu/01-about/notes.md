---
url: https://python3.info/performance/profiling-cpu/about.html
---

# Profiling About
* https://docs.python.org/3/whatsnew/3.15.html#tachyon-high-frequency-statistical-sampling-profiler
* Tracing profilers record every function call and return, which can be very slow and produce large amounts of data.
* Sampling profilers take periodic samples of the program's state, which is less intrusive and produces smaller amounts of data.

```pycon



```

## Built-in Profilers
* `profiling.sampling`: statistical sampling. Best for production profiling, CPU analysis, I/O bottlenecks, multithreaded applications and low-overhead performance investigation.
* `profiling.tracing`: deterministic tracing. Best for exact function-call counts, call graphs and detailed function-level execution analysis.
* Since Python 3.15 `python -m profile myfile.py` is deprecated
* Since Python 3.15 `python -m cProfile myfile.py` was renamed to `python -m profiling.tracing myfile.py`

```pycon



```

## Sampling vs Tracing
* Sampling results are statistical estimates. A short-running function might not appear in the profile.
* Tracing introduces overhead. Avoid interpreting traced execution times as representative production timings.
* Wall-clock and CPU-time profiles answer different questions. A function waiting for network I/O can dominate wall-clock time while consuming almost no CPU.
* Native extensions require particular attention. Python-level tracing does not provide the same visibility into native execution as sampling with --native.
* Profilers are not benchmarking tools. Use repeated, controlled benchmarks to measure actual performance improvements.

```pycon



```

## Further Reading
* https://creators.spotify.com/pod/profile/corepy/episodes/The-Megahertz-e35ffoi
* https://docs.python.org/3/howto/perf_profiling.html#perf-profiling
* https://docs.python.org/3/library/sys.monitoring.html#module-sys.monitoring
* https://docs.python.org/3/whatsnew/3.14.html#pep-768-safe-external-debugger-interface-for-cpython
* https://docs.python.org/3/whatsnew/3.15.html#tachyon-high-frequency-statistical-sampling-profiler
* https://open.spotify.com/episode/2eImjUUGM2w25yfDurw7aE
* https://open.spotify.com/episode/6UTlYsa61miMc9vwCaAyWm
* https://open.spotify.com/episode/7vM9RCJoG5FUzm8liHzZOZ
* https://peps.python.org/pep-0799/
* https://www.youtube.com/watch?v=BapKp2Zytb8
* https://www.youtube.com/watch?v=_r6bFhl6wR8
* https://www.youtube.com/watch?v=xKk7IXm0XO0

```pycon



```

