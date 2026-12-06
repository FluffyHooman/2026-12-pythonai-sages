---
url: https://python3.info/performance/profiling-cpu/time.html
---

# Profiling CPU
* A profile is a set of statistics that describes how often and for how long various parts of the program executed
* The profiler modules are designed to provide an execution profile for a given program, not for benchmarking purposes (for that, there is timeit for reasonably accurate results). This particularly applies to benchmarking Python code against C code: the profilers introduce overhead for Python code, but not for C-level functions, and so the C code would seem faster than any Python one.

```pycon



```

## Wall Time
* Wall time (elapsed time)
* Wall time is the time measured by a regular clock between the start and completion of an operation.
* CPU execution.
* Waiting for disk or network I/O.
* Waiting for locks and synchronization.
* Thread scheduling delays.
* Sleeping and other blocking operations.

```pycon



```

## CPU time
* CPU time (execution time)
* CPU time measures the time spent executing instructions on the CPU.
* CPU time is the time during which the CPU is actively executing instructions for a specific process or thread.
* CPU time is a measure of the actual processing time consumed by a program, excluding time spent waiting for I/O, sleeping, or being preempted by the operating system.
* CPU time is typically lower than wall time, especially for I/O-bound or multithreaded applications.

```pycon



```

## Wall Time vs CPU Time

```pycon



```

