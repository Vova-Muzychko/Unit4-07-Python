#!/usr/bin/env python3
# Created by: Vova M
# Created on: December 01, 2026
# This program prints the integers from 1000 to 2000, five per line.


def main():
    # Loop through all integers from 1000 to 2000 inclusive
    for counter in range(1000, 2001):
        # Check if 5 numbers have been printed on the current line
        if (counter + 1) % 5 == 0:
            # Print the 5th number and move to a new line
            print(counter)
        else:
            # Print the number followed by a space on the same line
            print(f"{counter} ", end="")


if __name__ == "__main__":
    main()
