import calendar


def parse_month(month_input: str) -> int:
    """
    Convert a month name or month number to an integer (1-12).
    """
    month_input = month_input.strip()

    if month_input.isdigit():
        month = int(month_input)
        if 1 <= month <= 12:
            return month
        raise ValueError("Month number must be between 1 and 12.")

    try:
        return list(calendar.month_name).index(month_input.capitalize())
    except ValueError:
        raise ValueError(f"Invalid month name: '{month_input}'")


def print_calendar_range() -> None:
    try:
        year = int(input("Enter the year: "))

        start_month = parse_month(
            input("Enter the starting month (name or number): ")
        )
        end_month = parse_month(
            input("Enter the ending month (name or number): ")
        )

        if end_month < start_month:
            raise ValueError(
                "Ending month must be greater than or equal to starting month."
            )

        print(
            f"\nThe calendar from "
            f"{calendar.month_name[start_month]} "
            f"to {calendar.month_name[end_month]} "
            f"for the year {year} is:\n"
        )

        for month in range(start_month, end_month + 1):
            print(calendar.month(year, month))

    except ValueError as error:
        print(f"Input error: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    print_calendar_range()
