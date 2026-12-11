def read_dfa(filename):
    f = open(filename)
    lines = f.read().split("\n")
    f.close()

    num_states = int(lines[0])
    start = int(lines[1])
    accepting = []
    for q in range(num_states):
        accepting.append(False)
    if lines[2] != "-":
        for q in lines[2].split():
            accepting[int(q)] = True
    delta = []
    for q in range(num_states):
        parts = lines[3 + q].split()
        delta.append([int(parts[0]), int(parts[1])])
    return delta, accepting, start