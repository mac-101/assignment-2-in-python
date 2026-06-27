import math


def print_primes(n):
    print(f"\nPrime numbers between 1 and {n} are:")

    for num in range(2, n + 1):
        is_prime = True

        for divisor in range(2, int(math.sqrt(num)) + 1):
            if num % divisor == 0:
                is_prime = False
                break

        if is_prime:
            print(num, end=" ")

    print()


def main():
    try:
        n = int(input("Enter a positive integer: "))

        if n < 2:
            raise ValueError("Number must be greater than or equal to 2.")

        print_primes(n)

    except ValueError as error:
        print(f"Input Error: {error}")

    except TypeError as error:
        print(f"Type Error: {error}")

    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")

    except Exception as error:
        print(f"Unexpected Error: {error}")


if __name__ == "__main__":
    main()