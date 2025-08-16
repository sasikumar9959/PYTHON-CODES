s="sasi"
frequency = {}
for i in s:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1
print(frequency)