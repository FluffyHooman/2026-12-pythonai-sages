---
url: https://python3.info/performance/microbenchmarking/about.html
---

# Optimization Micro-benchmarking

```pycon



```

## Evaluation
* Fresh start of Python process
* Clean memory before start
* Same data
* Same start conditions, CPU load, RAM usage, `iostat`
* Do not measure how long Python wakes up
* Check what you measure

```pycon



```

## PyPerformance
* `python -m pip install pyperformance`
* `python -m pyperformance run -b myfile.py` - run `myfile.py` benchmark

```pycon



```

