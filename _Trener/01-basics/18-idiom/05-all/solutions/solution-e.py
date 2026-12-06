result = all(value >= 1.0
             for row in rows
             for value in row
             if isinstance(value, int|float))