def count_reduced_fractions(n):

    phi = list(range(n + 1))

    # Euler Totient Sieve
    for i in range(2, n + 1):

        if phi[i] == i:  # i is prime

            for j in range(i, n + 1, i):
                phi[j] -= phi[j] // i

    result = 0

    for i in range(2, n + 1):
        result += phi[i]

    return result


# Input
d = int(input())

# Output
print(count_reduced_fractions(d))
