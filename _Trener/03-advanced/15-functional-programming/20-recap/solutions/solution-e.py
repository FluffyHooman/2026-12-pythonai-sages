def parse(line):
    *values, species = line.split(',')
    features = map(float, values)
    label = label_encoder[int(species)]
    return tuple(features) + (label,)


result = map(parse, lines)