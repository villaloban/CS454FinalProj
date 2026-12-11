
def count_accepted(delta, accepting, n):
    num_states = len(delta)
    num_symbols = len(delta[0])
    
    # allow 0 len strings. 
    # else init count
    prev = [1 if f else 0 for f in accepting]
    for i in range(n):
        curr = [0] * num_states
        for q in range(num_states):
            for a in range(num_symbols):
                curr[q] += prev[delta[q][a]]
        prev = curr

    # prev[0] always start state
    return prev[0]


def make_zeros(size):
    row = []
    for i in range(size):
        row.append(0)
    return row

def count_mistakes(delta, accepting, start, N):
    num_states = len(delta)
    width = 2 * N + 1

    mistakes = 0
    if accepting[start]:
        mistakes = 1

    f = []
    for q in range(num_states):
        row = make_zeros(width)
        if accepting[q]:
            row[N] = 1
        f.append(row)
    t = make_zeros(width)
    t[N] = 1

    read1 = delta[start][1]
    read0 = delta[start][0]

    for m in range(N):
        for i in range(width):
            s = i - N
            total = t[i]

            accepted = f[read1][i]
            if s + 1 >= 0:
                mistakes = mistakes + (total - accepted)
            else:
                mistakes = mistakes + accepted

            accepted = f[read0][i]
            if s - 1 <= 0:
                mistakes = mistakes + (total - accepted)
            else:
                mistakes = mistakes + accepted

        new_f = []
        for q in range(num_states):
            row = make_zeros(width)
            for i in range(1, width - 1):
                row[i] = f[delta[q][1]][i - 1] + f[delta[q][0]][i + 1]
            new_f.append(row)
        f = new_f
        new_t = make_zeros(width)
        for i in range(1, width - 1):
            new_t[i] = t[i - 1] + t[i + 1]
        t = new_t
    total_strings = 2 ** (N + 1) - 1
    return mistakes, total_strings