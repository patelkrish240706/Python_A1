while True:
    print("\n1. Read File")
    print("2. Write File")
    print("3. Append File")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        file = open("sample.txt", "r")
        print(file.read())
        file.close()

    elif choice == 2:
        file = open("sample.txt", "w")
        text = input("Enter text: ")
        file.write(text)
        file.close()
        print("Data written successfully.")

    elif choice == 3:
        file = open("sample.txt", "a")
        text = input("Enter text to append: ")
        file.write("\n" + text)
        file.close()
        print("Data appended successfully.")

    elif choice == 4:
        print("Program Ended")
        break

    else:
        print("Invalid Choice")