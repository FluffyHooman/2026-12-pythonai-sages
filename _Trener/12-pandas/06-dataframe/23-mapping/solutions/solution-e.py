def extract(cell):
    if not isinstance(cell, dict):
        return None
    return cell.get('summary')

result = (
    pd
    .DataFrame(data)
    .transpose()
    .map(extract)
)