---
url: https://python3.info/performance/profiling-cpu/tracing.html
---

# Profiling Tracing
* Deterministic profiler
* Deterministic tracing
* `profiling.tracing`
* Tracing profilers record every function call and return, which can be very slow and produce large amounts of data.
* Best for exact function-call counts, call graphs and detailed function-level execution analysis.

```pycon



```

## Profile Script

```pycon



```

## Profile Module

```pycon



```

## Sorting
* `-s`: sort by column, default is `time`.
* `time`: internal function execution time.
* `cumulative`: execution time including called functions.
* `calls`: number of function calls.
* `name`: alphabetical function ordering.

```pycon



```

## Save Output
* `-o` or `--output`: save output to file

```pycon



```

## Programmatic profiling
* Use `profiling.tracing` to profile a function or code block programmatically.

```pycon



```

## Working With Profile Data Programmatically

```pycon



```

