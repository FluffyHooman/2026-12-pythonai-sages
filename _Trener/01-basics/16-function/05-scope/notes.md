---
url: https://python3.info/basics/function/scope.html
---

# Function Scope
* Values defined in function does not leak out
* Functions has access to global values
* Shadowing is when you define variable with name identical to the one from outer scope
* After function return, the original value of a shadowed variable is restored
* `global` keyword allows modification of global variable
* Using `global` keyword is considered as a bad practice

```pycon



```

## Globals
* `globals()` returns a dictionary containing the global variables
* Each variable in the dictionary is a key-value pair where the key is the variable name and the value is the variable value

```pycon



```

## Locals
* `locals()` returns a dictionary containing the variables defined in the current scope
* `locals()` is useful for debugging and introspection

```pycon



```

## Local Scope
* Values defined in function does not leak out

```pycon



```

## Global Scope
* Functions has access to global values

```pycon



```

## Shadowing
* When variable in function has the same name as in outer scope
* Shadowing in a function is valid only in a function
* Shadowed variable will be deleted upon function return
* After function return, the original value of a shadowed variable is restored

```pycon



```

