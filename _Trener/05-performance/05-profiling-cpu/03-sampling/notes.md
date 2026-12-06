---
url: https://python3.info/performance/profiling-cpu/sampling.html
---

# Profiling Sampling
* Sampling profiler
* `profiling.sampling`
* Statistical sampling. Best for production profiling, CPU analysis, I/O bottlenecks, multithreaded applications and low-overhead performance investigation.
* Tachyon is a high-frequency statistical sampling profiler that provides low-overhead profiling for Python applications. It is designed to help developers identify performance bottlenecks and optimize their code.
* Tachyon has achieved a sampling frequency of 1,000,000 samples per second (1 MHz), which is significantly higher than traditional sampling profilers. This allows for more accurate profiling of short-lived functions and high-frequency events.
* https://docs.python.org/3/whatsnew/3.15.html#tachyon-high-frequency-statistical-sampling-profiler

```pycon



```

## Profile Script

```pycon



```

## Profile Module

```pycon



```

## Parameters
* `-d` or `--duration` - Duration of profiling in seconds
* `-i` or `--interval` - Sampling interval in microseconds
* `-m` or `--mode` - Profiling mode (wall, cpu, gil, exception)
* `wall` - Real elapsed time - General application profiling
* `cpu` - Actual CPU execution time - CPU-bound workloads
* `gil` - Time holding the GIL - Multithreading analysis
* `exception` - Execution associated with active exceptions - Exception-heavy workloads

```pycon



```

## Flame Graphs
* Identify functions consuming the most execution time.
* Identify expensive call hierarchies.
* Identify unexpectedly deep call stacks.
* Identify hot paths in complex applications.
* The width of a stack frame represents its contribution to the collected samples.

```pycon



```

## Attach to a Running Process
* Useful for profiling long-running services, workers and production applications.

```pycon



```

## Multithreaded applications
* By default, you can select whether to profile all threads or just the main thread.
* Use -a to profile all threads
* Identify uneven workload distribution.
* Identify thread contention.
* Identify blocking operations.
* Identify GIL bottlenecks.

```pycon



```

## Native extensions
* By default, native extensions are not profiled.
* Use `-n` or `--native` to profile native extensions.

```pycon



```

## Heatmaps
* Identify functions consuming the most execution time.
* Identify expensive call hierarchies.
* Identify unexpectedly deep call stacks.

```pycon



```

## Async Applications

```pycon



```

## Live profiling

```pycon



```

