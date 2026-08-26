import random
import threading
import time

STARTING_CREDIT = 100
SUBTRACT = 40
ADD = 25

def unsynchronized_once(delay=0.001):
    counter = {"value": STARTING_CREDIT}

    def subtractor():
        old = counter["value"]
        time.sleep(delay)
        counter["value"] = old - SUBTRACT

    def adder():
        old = counter["value"]
        time.sleep(delay)
        counter["value"] = old + ADD

    t1 = threading.Thread(target=subtractor)
    t2 = threading.Thread(target=adder)
    t1.start(); t2.start()
    t1.join(); t2.join()
    return counter["value"]

def peterson_once():
    counter = {"value": STARTING_CREDIT}
    flag = [False, False]
    turn = 0

    def enter(i):
        nonlocal turn
        j = 1 - i
        flag[i] = True
        turn = j
        while flag[j] and turn == j:
            time.sleep(0)

    def leave(i):
        flag[i] = False

    def subtractor():
        enter(0)
        try:
            old = counter["value"]
            time.sleep(0.0005)
            counter["value"] = old - SUBTRACT
        finally:
            leave(0)

    def adder():
        enter(1)
        try:
            old = counter["value"]
            time.sleep(0.0005)
            counter["value"] = old + ADD
        finally:
            leave(1)

    t1 = threading.Thread(target=subtractor)
    t2 = threading.Thread(target=adder)
    t1.start(); t2.start()
    t1.join(); t2.join()
    return counter["value"]

if __name__ == "__main__":
    print("Unsynchronized runs:")
    bad = []
    for i in range(5):
        value = unsynchronized_once()
        bad.append(value)
        print(f"Run {i+1}: {value}")
    print("At least one run differs from 85:", any(v != 85 for v in bad))
    print()

    print("Peterson-protected runs:")
    good = []
    for i in range(5):
        value = peterson_once()
        good.append(value)
        print(f"Run {i+1}: {value}")
    print("All protected runs equal 85:", all(v == 85 for v in good))
