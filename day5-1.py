import itertools

class Microwave():
    def __init__(self, initial_value = 0):
        self.value = initial_value

    def but_5(self):
        value_string = str(self.value)
        if value_string == "0":
            self.value = 5
        else:
            value_string += "5"
            self.value = int(value_string)

    def but_9(self):
        value_string = str(self.value)
        if value_string == "0":
            self.value = 9
        else:
            value_string += "9"
            self.value = int(value_string)

    def but_times7(self):
        self.value *= 7

    def but_times6(self):
        self.value *= 6

    def but_1to9(self):
        value_string = str(self.value)
        value_string = value_string.replace("1", "9")
        self.value = int(value_string)

    def but_0to8(self):
        value_string = str(self.value)
        value_string = value_string.replace("0", "8")
        self.value = int(value_string)

    def but_oct(self):
        value_string = oct(self.value)
        value_string = value_string[2:]
        self.value = int(value_string)

    def but_bksp(self):
        value_string = str(self.value)
        value_list = list(value_string)
        value_list.pop()
        if not value_list:
            value_list.append("0")
        value_string = "".join(value_list)
        self.value = int(value_string)

    def but_div2(self):
        self.value = int(self.value / 2)

mw = Microwave(0)

action_list = {
    1: mw.but_bksp,
    2: mw.but_times6,
    3: mw.but_0to8,
    4: mw.but_1to9,
    5: mw.but_5,
    6: mw.but_9,
    7: mw.but_times7,
    8: mw.but_oct,
    9: mw.but_div2
}
result = 0
for i in range(0, 10000):
    result += i

print(result)