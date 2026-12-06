for paragraph in re.finditer(PATTERN, DATA):
    content = paragraph.group(1)
    if content.startswith('We choose'):
        result = content