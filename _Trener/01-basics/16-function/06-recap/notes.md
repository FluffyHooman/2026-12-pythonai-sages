---
url: https://python3.info/basics/function/recap.html
---

# Function Recap
* Automate repetitive tasks
* Allow code reuse
* Improve code readability
* Clean-up code
* Allow easier refactoring

```pycon



```

## Define and Call
* Use `snake_case`
* Do not use `camelCase`
* Do not use `PascalCase`
* Use `pass` keyword to define empty function

```pycon



```

## Return and Capture Results
* There could be multiple `return` keywords in a function
* Code after first `return` will not execute
* Function in Python always returns a value
* Function will `return None` if no explicit return is specified

```pycon



```

## Parameters
* Parameter - what you specify while defining a function
* Parameters could be required or default
* Required parameter - necessary to call that function, specified at leftmost side
* Default parameter - optional to call that function, has default value, can be overridden, specified at rightmost side

```pycon



```

## Arguments
* Argument - what you specify while calling a function
* Arguments could be positional or keyword
* Positional argument - value passed to function resolved by position - order is important
* Keyword argument - value passed to function resolved by name - order is not important

```pycon



```

## Scope
* Function can have local variables
* Local variables are destroyed when function returns
* Functions can access variables in global scope
* Global variables are not destroyed when function returns
* Shadowing is when you define local variable with the same name as variable global scope
* Function will prefer local variable over global
* After function return, the original value of a shadowed variable is restored
* Function can modify global variables using `global` keyword (this is a bad practice)
* Builtin function `globals()` returns dictionary of global variables
* Builtin function `locals()` returns dictionary of local variables
* In global scope `locals()` and `globals()` are the same
* In function scope `locals()` and `globals()` are different

```pycon



```

