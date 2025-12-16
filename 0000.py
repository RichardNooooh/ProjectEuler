import argparse

def run(N: int) -> int:
    square_sum = 0
    for i in range(1, N + 1):
        if i % 2 == 1:
            square_sum += i * i
    return square_sum


if __name__ == "__main__":
    parser = argparse.ArgumentParser(prog='Project Euler')
    parser.add_argument('--N', type=int)
    args = parser.parse_args()
    print(run(args.N))

