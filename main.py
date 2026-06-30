def reverse_string(text: str) -> str:
    return text[::-1]


def main() -> None:
    user_input = input("Enter a string: ")
    print("Reversed string:", reverse_string(user_input))


if __name__ == "__main__":
    main()
