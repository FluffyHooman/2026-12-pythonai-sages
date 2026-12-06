---
url: https://python3.info/design-patterns/structural/bridge.html
---

# Bridge
* EN: Bridge
* PL: Most
* Type: object

```pycon



```

## Pattern
* Nested hierarchies of classes

```pycon



```

## Problem
* Every time you want to add new manufacturers remote control, you need to add two classes of `ManufacturerRemoteControl` and `ManufacturerAdvancedRemoteControl`
* If you add new another type of remote control, such as `MovieRemoteControl` you now has to implement three classes

```pycon



```

## Solution
* Hierarchy grows in two different directions
* We can split complex hierarchy into two hierarchies which grows independently

```pycon



```

