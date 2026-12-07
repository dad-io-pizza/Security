if __name__ == "__main__":
    secret_code = input("Enter secret code: ")
    code_length = len(secret_code)
    if code_length == 0:
        print("Error: Empty Code")
    first_char = secret_code[0]
    last_char = secret_code[-1]
    if code_length == 1:
        try:

            secret_code = int(secret_code)
            print(type(secret_code))
        except:
            print("Error: Must Be Valid Integer")
    print(f"The secret code is {code_length} characters long.")
    print(f"First character: {first_char}")
    print(f"Last character: {last_char}")

    mid_index = code_length // 2

    if code_length % 2 == 0:
        center_chars = secret_code[mid_index - 1 : mid_index +1]

    else:
        center_chars = secret_code[mid_index]

    print(f"Center character(s): {center_chars}")

