colors = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
instructions = ""
with open("day-2/data.txt") as f:
    instructions = f.read()
    instructions = list(instructions)
print(instructions)
def distance(start, end):
    start = colors[start]
    end = colors[end]
    if start == end:
        return 6
    elif start < end:
        return end - start
    else: # start > end, loop back
        return end - start + 6
sum = 0
current = "r"
for next in instructions:
    sum += distance(current, next)
    current = next
print(sum)


# conceptual plan
# instructions are encoded as series to go to
# they are essentially positions, and you just need to traverse down the array and loop
