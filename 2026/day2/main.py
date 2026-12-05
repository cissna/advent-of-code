input_data = None
with open('data.txt') as f:
    input_data = f.read()
        
assert input_data

usable = input_data.strip().split('\n')[0]
part1 = False


def part1_function(usable):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    doubled = order * 2
    distances = {}
    for first_index, start_letter in enumerate(order):
        distances[start_letter] = {}
        for end_letter in order:
            distances[start_letter][end_letter] = 1 + doubled[first_index+1:].index(end_letter)
    last_letter = 'r'
    total = 0
    for next_letter in usable:
        total += distances[last_letter][next_letter]
        last_letter = next_letter
    return total
if part1:
    print(part1_function(usable))
else:
    from collections import Counter
    counter = Counter(usable)
    string = ""
    for key in ['r', 'v', 'b', 'g', 'y', 'o']:
        string += key * counter[key]
    print(part1_function(string))