import itertools

def but_5(value):
    value_string = str(value)
    if value_string == "0":
        return 5
    else:
        value_string += "5"
        return int(value_string)

def but_9(value):
    value_string = str(value)
    if value_string == "0":
        return 9
    else:
        value_string += "9"
        return int(value_string)

def but_times7(value):
    return value * 7

def but_times6(value):
    return value * 6

def but_1to9(value):
    value_string = str(value)
    value_string = value_string.replace("1", "9")
    return int(value_string)

def but_0to8(value):
    value_string = str(value)
    value_string = value_string.replace("0", "8")
    return int(value_string)

def but_oct(value):
    value_string = oct(value)
    value_string = value_string[2:]
    return int(value_string)

def but_bksp(value):
    value_string = str(value)
    value_list = list(value_string)
    value_list.pop()
    if not value_list:
        value_list.append("0")
    value_string = "".join(value_list)
    return int(value_string)

def but_div2(value):
    return int(value / 2)

action_list = [
    but_bksp,
    but_times6,
    but_0to8,
    but_1to9,
    but_5,
    but_9,
    but_times7,
    but_oct,
    but_div2
]

results_total = [0]
results_in_queue = [0]

while results_in_queue:
    result_to_test = results_in_queue.pop(0)
    for action in action_list:
        input_value = result_to_test
        new_result = action(input_value)
        if new_result > 9999:
            continue
        if new_result not in results_total:
            results_total.append(new_result)
            results_in_queue.append(new_result)
            print(f"New result: {new_result}")

total_sum = 0
for value in results_total:
    total_sum += value

print(total_sum)