sentences = TEXT.split('.')

for sentence in sentences:
    sentence = sentence.strip()
    words = sentence.replace(',', '').split(' ')
    letters = tuple(sentence.replace(' ', '').replace(',', ''))
    characters = tuple(sentence.replace(',', ''))
    commas = sentence.count(',')

    result['sentences'] += 1
    result['words'] += len(words)
    result['letters'] += len(letters)
    result['characters'] += len(characters)
    result['commas'] += commas

    for word in words:
        if word.endswith('ly'):
            result['adverbs'] += 1