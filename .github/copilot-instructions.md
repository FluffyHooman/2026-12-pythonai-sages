# Copilot Instructions

## On Autocompletion

- Suggest names for classes: `User`, `Admin`, `Account`
- Suggest names for methods: `__init__`, `login`, `logout`
- Suggest names for variables: `firstname`, `lastname`
- Suggest names for `__init__` parameters: `self`, `firstname`, `lastname`
- In `__repr__` method define variable:
    * `clsname = self.__class__.__name__`
    * `firstname = self.firstname`
    * `lastname = self.lastname`
    * Use f-string to return: `f'<{clsname} firstname={firstname} lastname={lastname}>'`
- For example data in `list[dict]` format use this:

    ```python
    DATA = [
        {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30},
        {'firstname': 'Bob', 'lastname': 'Blackthorn', 'age': 31},
        {'firstname': 'Carol', 'lastname': 'Corn', 'age': 32},
        {'firstname': 'Dave', 'lastname': 'Durian', 'age': 33},
        {'firstname': 'Eve', 'lastname': 'Elderberry', 'age': 34},
        {'firstname': 'Mallory', 'lastname': 'Melon', 'age': 15},
    ]
    ```
- For example data in `list[tuple]` format use this:
    ```python
    DATA = [
        ('firstname', 'lastname', 'age'),
        ('Alice', 'Apricot', 30),
        ('Bob', 'Blackthorn', 31),
        ('Carol', 'Corn', 32),
        ('Dave', 'Durian', 33),
        ('Eve', 'Elderberry', 34),
        ('Mallory', 'Melon', 15),
    ]
    ```
- For other suggestions use `src/about/references.rst` file as a guide.
- When suggesting lastname for `Alice` use `Apricot`.
- When suggesting lastname for `Bob` use `Blackthorn`.
- When suggesting lastname for `Carol` use `Corn`.
- When suggesting lastname for `Dave` use `Durian`.
- When suggesting lastname for `Eve` use `Elderberry`.
- When suggesting lastname for `Mallory` use `Melon`.
