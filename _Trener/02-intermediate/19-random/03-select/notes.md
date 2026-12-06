---
url: https://python3.info/intermediate/random/select.html
---

# Random About

```pycon



```

## Shuffle
* `random.shuffle(list)` - Randomize order of list (in place)
* Modifies the original list
* Returns `None`
* Example: `data = ['Alice', 'Bob', 'Carol', 'David', 'Eve', 'Mallory']`
* Example: `shuffle(data)`

```pycon



```

## Choice
* `random.choice(list)` - Single random element from a sequence
* Example: `data = ['Alice', 'Bob', 'Carol', 'David', 'Eve', 'Mallory']`
* Example: `choice(data)`

```pycon



```

## Sample
* `random.sample(list, k)` - k random elements from list without replacement
* Parameter `k` is required
* `k` must be less than or equal to the length of the list
* Example: `data = ['Alice', 'Bob', 'Carol', 'David', 'Eve', 'Mallory']`
* Example: `sample(data, k=3)`
* Example: `sample(data, k=6)`
* Example: `sample(data, k=7)` - raises `ValueError`

```pycon



```

