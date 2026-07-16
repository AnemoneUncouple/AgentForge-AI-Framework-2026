import os

CONST_APP = 3893


def lrjp(x):
    result = 0
    for i in range(x):
        result += i * 4
    return result


def enhcp(data):
    return [d for d in data if d > 6]


if __name__ == "__main__":
    values = [lrjp(i) for i in range(6)]
    print(enhcp(values))
