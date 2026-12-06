result = [{'species': species, 'mean': mean(*values)}
          for *values, species in DATA[1:]]

# %% Alternatively
result = []
for *values, species in DATA[1:]:
    result.append({'species': species, 'mean': mean(*values)})