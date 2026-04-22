def display_statement(mini_statement):
    print("\n--- Mini Statement ---")
    if not mini_statement:
        print("Koi recent transaction nahi hai.")
    else:
        for entry in mini_statement:
            print(entry)
    print("----------------------")
