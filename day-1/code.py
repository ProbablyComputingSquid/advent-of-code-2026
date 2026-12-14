data = ""
numbers = {}
with open("day-1/data.txt") as f:
    data = f.read().split("\n")

for line in data:
    if line:
        number = int(line)
        numbers[number] = numbers.get(number, 0) + 1
sorted_numbers = dict(sorted(numbers.items(), key=lambda item: item[1]))
final_num = 1
for i in range(3):
    
    key, value = list(sorted_numbers.items())[i]
    print(f"Key: {key}, Value: {value}")
    final_num *= key
print(final_num)