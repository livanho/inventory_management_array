def duplicate_zeros(inventory: list[int]) -> None:
    """Duplicate each zero in-place, shifting the remaining elements right.

    The list length is preserved; values shifted beyond the original size are dropped.
    """
    n = len(inventory)
    possible_dups = 0
    last = n - 1

    # Count how many zeros can be duplicated within array bounds.
    i = 0
    while i <= last - possible_dups:
        if inventory[i] == 0:
            if i == last - possible_dups:
                inventory[last] = 0
                last -= 1
                break
            possible_dups += 1
        i += 1

    # Shift from right to left to avoid overwriting unread values.
    j = last - possible_dups
    while j >= 0:
        if inventory[j] == 0:
            inventory[j + possible_dups] = 0
            possible_dups -= 1
            inventory[j + possible_dups] = 0
        else:
            inventory[j + possible_dups] = inventory[j]
        j -= 1


def main() -> None:
    inventory1 = [4, 0, 1, 3, 0, 2, 5, 0]
    duplicate_zeros(inventory1)
    print(inventory1)  # [4, 0, 0, 1, 3, 0, 0, 2]

    inventory2 = [3, 2, 1]
    duplicate_zeros(inventory2)
    print(inventory2)  # [3, 2, 1]


if __name__ == "__main__":
    main()
