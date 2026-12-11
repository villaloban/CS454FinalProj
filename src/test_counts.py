import random
import time
from dfa_file import read_dfa
from counting import count_mistakes

def in_L(w):
    ones = 0
    zeros = 0
    for char in w:
        if char == '1':
            ones += 1
        else:
            zeros += 1
    if ones > zeros:
        return True
    if ones == zeros and len(w) > 0 and w[0] == "1":
        return True
    return False

def all_strings(length):
    result = [""]
    for i in range(length):
        bigger = []
        for w in result:
            bigger.append(w + "0")
            bigger.append(w + "1")
        result = bigger
    return result

def brute_force(delta, accepting, start, N):
    wrong = 0
    for length in range(N + 1):
        for w in all_strings(length):
            q = start
            for char in w:
                if char == "0":
                    q = delta[q][0]
                else:
                    q = delta[q][1]
            if accepting[q] != in_L(w):
                wrong += 1
    return wrong

def random_dfa(num_states, seed):
    rng = random.Random(seed)
    delta =[]
    accepting = []
    for q in range(num_states):
        delta.append([rng.randrange(num_states), rng.randrange(num_states)])
        if rng.random() < 0.5:
            accepting.append(True)
        else:
            accepting.append(False)
    start = rng.randrange(num_states)
    return delta, accepting, start


def check(name , delta, accepting, start, N):
    fast = count_mistakes(delta, accepting, start, N)[0]
    slow = brute_force(delta, accepting, start, N)
    if fast != slow:
        print("FAIL:", name, "N =", N, "fast =", fast, "slow =", slow)
        return False
    return True

def main():
    passed = 0
    failed = 0

    files = ["ends_with_1", "starts_with_1", "reject_all", "counter_k1", "counter_k5"]
    for name in files:
        delta, accepting, start = read_dfa("../dfas/" + name + ".txt")
        for N in range(13):
            if check(name, delta, accepting, start, N):
                passed += 1
            else:
                failed += 1

    for seed in range(200):
        num_states = 1 + seed % 12
        delta, accepting, start = random_dfa(num_states, seed)
        N = seed % 13
        if check("random seed " + str(seed), delta, accepting, start, N):
            passed += 1
        else:
            failed += 1

    print("brute force checks passed", passed, " failed:", failed)
    delta, accepting , start = random_dfa(100,12345)
    begin = time.time()
    count_mistakes(delta, accepting, start, 100)
    print("100 states, N = 100:", round(time.time() - begin, 3), "seconds")

if __name__ == "__main__":
    main()