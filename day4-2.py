def compare_2_lists(og, new):
    for i in range(len(og)):
        if i > len(new) - 1:
            break

        if og[i] == "?" or new[i] == "?":
            continue

        if og[i] != new[i]:
            return False

    return True

with open("day4_input.txt") as infile:
    input_list = []
    for line in infile:
        line = line.strip()
        input_list.append(line)

    line = "".join(input_list)
    work_list = list(line)

    for div in range(1, int(len(work_list) / 2)):
        print(f"Attempting div {div}")
        list_chunks = [work_list[x: x+div] for x in range(0, len(work_list), div)]

        if all(values == "?" for values in list_chunks[0]):
            continue

        for chunk in list_chunks[1:]:
            if not compare_2_lists(list_chunks[0], chunk):
                print(f"Div {div} does not repeat")
                break

        else:
            print(f"Div {div} repeats, gg!")
            exit()

    print("Exiting..")