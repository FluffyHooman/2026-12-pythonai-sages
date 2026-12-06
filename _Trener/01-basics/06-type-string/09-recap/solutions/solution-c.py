result = (
    DATA
    .upper()
    .removeprefix('UL.')
    .replace('\t', '')
    .strip()
    .title()
    .replace('3', 'III')
)