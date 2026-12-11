import random

def writing_dfa(filename, delta, accepting, start):
    f = open(filename, 'w')
    f.write(str(len(delta)) + '\n')
    f.write(str(start) + '\n')
    acc = ""
    for q in range(len(delta)):
        if accepting[q]:
            acc += str(q) + " "
    if acc == "":
        f.write("-\n")
    else:
        f.write(acc.strip() + "\n")
    for q in range(len(delta)):
        f.write(str(delta[q][0]) + " " + str(delta[q][1]) + "\n")
    f.close()

def counter_dfa(k):
    width = 2 * k + 1
    num_states = 1 + 2 * width
    delta = []
    accepting = []
    for q in range(num_states):
        delta.append([0, 0])
        accepting.append(False)

    delta[0][0] = 1 + (-1 + k)
    delta[0][1] = 1 + width + (1 + k)

    for first in range(2):
        for c in range(-k, k + 1):
            q = 1 + first * width + (c + k)
            down = c - 1
            if down < -k:
                down = -k
            up = c + 1
            if up > k:
                up = k
            delta[q][0] = 1 + first * width + (down + k)
            delta[q][1] = 1 + first * width + (up + k)
            if c > 0:
                accepting[q] = True
            if c == 0 and first == 1:
                accepting[q] = True
    return delta, accepting, 0

def random_dfa(num_states, seed):
    rng = random.Random(seed)
    delta = []
    accepting = []
    for q in range(num_states):
        delta.append([rng.randint(0, num_states - 1), rng.randint(0, num_states - 1)])
        accepting.append(rng.choice([True, False]))
    start = rng.randint(0, num_states - 1)
    return delta, accepting, start

def main():
    for k in [10, 24]:
        delta, accepting, start = counter_dfa(k)
        writing_dfa("../dfas/counter_k" + str(k) + ".txt", delta, accepting, start)
    delta, accepting, start = random_dfa(100, 2026)
    writing_dfa("../dfas/random_100.txt", delta, accepting, start)
    print("wrote counter_k10.txt, counter_k24.txt, random_100.txt in dfas/")

if __name__ == "__main__":
    main()