def age_calculation():
  name = input("Enter your name: ")
  age = int(input("Enter you age: "))

  Year = 2025-age + 100
  return(name, "will turn 100 in year", Year)
age_calculation()


def age_calculation():
    name = input("Enter your name: ")
    try:
        age = int(input("Enter your age: "))
    except ValueError:
        print("Invalid age. Please enter a number.")
        return None

    Year = 2025 - age + 100
    message = f"{name} will turn 100 in year {Year}"
    return message
msg = age_calculation()
if msg:
    while True:
        try:
            times = int(input("How many times should I print the message? "))

            if times > 10:
                confirm = input("Are you sure? (yes/no): ").lower()
                if confirm not in ["yes", "y"]:
                    print("Okay, cancelled.")
                    break

            for _ in range(times):
                print(msg)
            break

        except ValueError:
            print("Please enter a valid number.")


