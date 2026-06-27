def assign_department(name, age, gender):
    # Check eligibility
    if age < 18 or age > 50:
        return f"Sorry {name}, you are not eligible for employment."

    gender = gender.strip().lower()

    # Normalize gender input
    if gender in ("male", "m"):
        if age < 25:
            department = "Customer Care"
        elif age < 45:
            department = "Engineering"
        else:
            department = "Security"

    elif gender in ("female", "f"):
        if age < 31:
            department = "Customer Care"
        else:
            department = "Admin"

    else:
        return "Invalid gender. Enter Male/M or Female/F."

    return f"{name} has been posted to the {department} Department."


def get_continue_choice():
    """
    Returns True for yes/y and False for no/n.
    """
    while True:
        choice = input(
            "\nProcess another applicant? (Yes/Y or No/N): "
        ).strip().lower()

        if choice in ("yes", "y"):
            return True
        elif choice in ("no", "n"):
            return False
        else:
            print("Invalid choice. Please enter Yes/Y or No/N.")


def main():
    while True:
        try:
            name = input("\nEnter applicant's name: ").strip()

            age = int(input("Enter age: "))

            gender = input(
                "Enter gender (Male/M or Female/F): "
            ).strip()

            print(assign_department(name, age, gender))

            if not get_continue_choice():
                print("\nRecruitment process ended.")
                break

        except ValueError:
            print("Error: Age must be a valid whole number.")

        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            break

        except Exception as error:
            print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()