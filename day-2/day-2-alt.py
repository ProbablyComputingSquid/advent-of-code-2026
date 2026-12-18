colors = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
count = {"r":0, "v":0, "b":0, "g":0, "y":0,"o":0} # ideal traverse order
instructions = ""
with open("day-2/test.txt") as f:
    instructions = f.read()
    instructions = list(instructions)
print(instructions)
print(list(colors.keys())[3])
for char in instructions:
    count[char] += 1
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
for char, num in count:
    sum += 6 * (num + 1)
    
    # jump for each instruction, and then pseudojump back to the next viable one
    sum -= 1

print(sum)
# conceptual plan
# instructions are encoded as series to go to
# they are essentially positions, and you just need to traverse down the array and loop
# and if you just index all the instructions into a dictionary than you can just repeat the most viable instruction without constantly traversing