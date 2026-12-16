with open("day1_input.txt") as infile:
    

    number_counts = {}
    for number in infile:
        number = number.strip()
        if number not in number_counts.keys():
            number_counts[number] = 1
            continue
        number_counts[number] += 1

print(number_counts)
#sorted_counts = sorted(number_counts, key = number_counts.get)
#print(sorted_counts)

top3_keys = sorted(number_counts, key = number_counts.get)[:3]
result = 1
for key in top3_keys:
    result *= int(key)
print(result)