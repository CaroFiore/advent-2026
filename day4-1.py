import re
import itertools

def try_solution(line, solution, max_iter = 5):
    pattern = line.replace("?", ".")
    for i in range(max_iter):
        i += 1
        if re.match(pattern, solution * i):
            print(f"Found! Matched {solution * i} on pattern {pattern}")
            return True
    return False

def find_longest_line_in_file(path):
    max_length = 0
    with open(path) as infile:
        for line in infile:
            line = line.strip()
            if len(line) > max_length:
                max_length = len(line)
    return max_length

def brute_force_line(line, chars, longest_line_length):
    total_instructions = 0
    for i in range(longest_line_length):
        i += 1
        combinations = itertools.product(chars, repeat = i)
        for comb in combinations:
            comb_string = "".join(comb)
            result = try_solution(line, comb_string)
            if result:
                total_instructions += len(comb_string)
                print(f"Solution {comb} works for {line} with {len(comb_string)} instructions")
                return total_instructions


with open("day4_input.txt") as infile:
    longest_line_length = find_longest_line_in_file("day4_input.txt")
    print(f"Longest line in file: {longest_line_length}")

    total_instructions = 0
    total_easy_solves = 0
    total_unsolved = 0

    for line in infile:
        line = line.strip()
        chars = set(line)
        chars = list(chars)
        if "?" in chars:
            chars.remove("?")

        if not chars:
            total_instructions += 1
            continue
        if len(chars) == 1:
            total_instructions += 1
            continue

        brute_result = brute_force_line(line, chars, longest_line_length)
        if brute_result > 0:
            total_instructions += brute_result
            continue

        print(f"Unsolved: {line}")
        total_unsolved += 1

    print(f"total unsolved: {total_unsolved}")
    print(f"total instructions: {total_instructions}")