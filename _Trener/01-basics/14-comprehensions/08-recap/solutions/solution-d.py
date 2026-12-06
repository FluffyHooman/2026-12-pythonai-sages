features_train = [row[:-1] for row in rows[:split]]
features_test = [row[:-1] for row in rows[split:]]
labels_train = [row[-1] for row in rows[:split]]
labels_test = [row[-1] for row in rows[split:]]