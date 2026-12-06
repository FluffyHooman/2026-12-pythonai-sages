def clean(text):
    return (text
        # Convert to common format
        .lower()
        .strip()

        # Remove unwanted whitespaces
        .replace('\n', ' ')
        .replace('\t', ' ')
        .replace(' ', ' ')
        .replace('    ', ' ')
        .replace('   ', ' ')
        .replace('  ', ' ')
        .strip()

        # Remove unwanted special characters
        .replace('!', '')
        .replace('@', '')
        .replace('#', '')
        .replace('$', '')
        .replace('%', '')
        .replace('^', '')
        .replace('&', '')
        .replace('*', '')
        .replace('(', '')
        .replace(')', '')
        .replace('+', '')
        .replace('=', '')
        .replace('_', '')
        .replace('\\', '')
        .replace("'", '')
        .replace('"', '')
        .replace(',', '')
        .replace(';', '')
        .replace(';', '')
        .strip()

        # Remove unwanted fragments
        .removeprefix('ulica')
        .removeprefix('osiedle')
        .removeprefix('plac')
        .removeprefix('aleja')
        .removeprefix('ul.')
        .removeprefix('os.')
        .removeprefix('pl.')
        .removeprefix('al.')
        .removeprefix('ul ')
        .removeprefix('os ')
        .removeprefix('pl ')
        .removeprefix('al ')
        .strip()

        # Replace numbers
        .replace('trzeciego', 'III')
        .replace('drugiego', 'II')
        .replace('pierwszego', 'I')
        .replace('3', 'III')
        .replace('2', 'II')
        .replace('1', 'I')
        .strip()

        # Formatting output
        .title()
        .replace('Iii', 'III')
        .replace('Ii', 'II')
        .strip()
    )