---
url: https://python3.info/basics/unpack/slice.html
---

# Unpack Slice
* Slice argument must be `int` (positive, negative or zero)
* `sequence[start:stop:step]`
* `start` is inclusive, defaults to `0`
* `stop` is exclusive, defaults to `len(sequence)`
* `step` defaults to `1`
* `data = ['Alice', 'Bob', 'Carol', 'Dave', 'Eve', 'Mallory']`

```pycon



```

## Slice Forwards
* `sequence[start:stop]`
* `start` is inclusive
* `stop` is exclusive
* `data[0:3]`
* `data[3:6]`
* `data[1:5]`

```pycon



```

## Step
* `sequence[start:stop:step]`
* `step` defaults to `1`
* Every `n`-th element
* `data[0:6]`
* `data[0:6:1]`
* `data[0:6:2]`
* `data[0:6:3]`

```pycon



```

## Default Start
* `sequence[:stop]`
* `start` defaults to `0`
* `data[0:3]`
* `data[:3]`

```pycon



```

## Default Stop
* `sequence[start:]`
* `stop` defaults to `len(sequence)`
* `data[3:6]`
* `data[3:]`

```pycon



```

## Default Start/Stop/Step
* `sequence[:]`
* `sequence[::]`
* `start` defaults to `0`
* `stop` defaults to `len(sequence)`
* `step` defaults to `1`
* `data[:]`
* `data[::]`

```pycon



```

## Default Step
* `sequence[::step]`
* `step` defaults to `1`
* `data[::]`
* `data[::1]`
* `data[::2]`
* `data[::3]`

```pycon



```

## Slice Backwards
* Negative index starts from the end and go right to left
* `data[:-3]`
* `data[-3:]`

```pycon



```

## Step Backwards
* `data[::-1]`
* `data[::-2]`
* `data[6:0:-1]`
* `data[0:6:-1]`

```pycon



```

## Out of Range
* `data[:100]`
* `data[100:]`

```pycon



```

## Index Arithmetic
* `data[start:stop:step]`
* `data[start+1:stop-1:step]`

```pycon



```

## Slice Errors
* `data[1.0:]`
* `data['Alice':'Mallory']`
* `data[::0]`

```pycon



```

## Slice str

```pycon



```

## Slice tuple

```pycon



```

## Slice list

```pycon



```

## Slice set

```pycon



```

## Slice dict
* Slicing on `dict` is not possible

```pycon



```

## Nested Sequences

```pycon



```

## Column Selection

```pycon



```

## Recap
* `sequence[start:stop:step]`
* Slice arguments `start`, `stop`, `step` must be `int` (positive, negative or zero)
* `start` is inclusive, defaults to `0`
* `stop` is exclusive, defaults to `len(sequence)`
* `step` defaults to `1`

```pycon



```

