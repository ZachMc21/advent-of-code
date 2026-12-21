#Sources: https://www.geeksforgeeks.org/python/how-to-read-from-a-file-in-python/

# Open the file in read mode
file = open("01-input.txt", "r")
# Read the entire content of the file
content = file.read()
# Close the file
file.close()

entries = content.splitlines()
raw_data_len = len(entries)
for i in range(0, raw_data_len):
    entries[i] = int(entries[i])
print(entries)

entries.sort()
print("ORIGINAL LIST, SORTED:")
print(entries)

keys = []
values = [0] * (999-99)
d = {k: v for k, v in zip(keys, values)}

for i in range(0, len(entries)):
    if(entries[i] not in list(d.keys())):
        d[entries[i]] = 1
    else:
        d[entries[i]] += 1

print("KEY-VALUE DICTIONARY")
print(d)

print("KEY-VALUE DICTIONARY, SORTED")
d_sorted = {}
for key in sorted(d, key=d.get):
    d_sorted[key] = d[key]
print(d_sorted)

print("THREE HIGHEST KEYS")
max_values = []
for i in range(0, 3):
    val = max(d_sorted, key=d_sorted.get)
    max_values.append(val)
    d_sorted.pop(val)

print("FINAL ANSWER - PART 1")
ans_max = 1
for i in range(0, len(max_values)):
    ans_max = ans_max * max_values[i]
print("Three highest keys, multipled together: " + str(ans_max))

print("THREE LOWEST KEYS")
min_values = []
for i in range(0, 3):
    val = min(d_sorted, key=d_sorted.get)
    min_values.append(val)
    d_sorted.pop(val)
print(min_values)

print("FINAL ANSWER - PART 2")
ans_min = 1
for i in range(0, len(min_values)):
    ans_min = ans_min * min_values[i]
print("Three lowest keys, multipled together: " + str(ans_min))