features = []
labels = []
decoder = {}
encoder = {}
i = 0

for row in rows:
    values = row[:-1]
    species = row[-1]

    if species not in encoder:
        encoder[species] = i
        decoder[i] = species
        i += 1

    features.append(values)
    labels.append(encoder[species])