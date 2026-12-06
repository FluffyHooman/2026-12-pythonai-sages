---
url: https://python3.info/performance/profiling-mem/about.html
---

# Profiling Mem

```pycon



```

## Memory Profiler
* Memory Profiler is a Python module for monitoring memory consumption of a process as well as line-by-line analysis of memory consumption for Python programs.
* https://github.com/pythonprofilers/memory_profiler
* https://pypi.org/project/memory-profiler/
* `python -m pip install memory-profiler`
* `python -m memory_profiler myfile.py`
* `from memory_profiler import profile, memory_usage`
* `@profile`
* `usage = memory_usage((func, (arg1, arg2), {'kwarg1': 'val'}))`
* `python -m mprof run myfile.py`
* `python -m mprof plot` - requires `matplotlib` to run

```pycon



```

