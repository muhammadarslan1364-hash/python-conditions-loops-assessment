
def get_percentage(prompt):
    """Read and validate a percentage between 0 and 100."""
    while True:
        try:
            value = float(input(prompt).strip())
            if 0 <= value <= 100:
                return value
            print("Invalid input: enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input: please enter a number.")


def get_income():
    """Read and validate a non-negative monthly family income."""
    while True:
        try:
            income = float(input("Enter monthly family income (Rs.): ").strip())
            if income >= 0:
                return income
            print("Invalid input: income cannot be negative.")
        except ValueError:
            print("Invalid input: please enter a valid amount.")


def main():
    print("=" * 48)
    print("       STUDENT SCHOLARSHIP ELIGIBILITY")
    print("=" * 48)

    # Keep asking until a non-empty student name is supplied.
    while True:
        name = input("Enter student's name: ").strip()
        if name:
            break
        print("Name cannot be empty. Please try again.")

    marks = get_percentage("Enter marks percentage (0-100): ")
    attendance = get_percentage("Enter attendance percentage (0-100): ")
    income = get_income()

    reasons = []
    if marks < 80:
        reasons.append("Marks are below the required 80%.")
    if attendance < 85:
        reasons.append("Attendance is below the required 85%.")
    if income > 50000:
        reasons.append("Monthly family income is above Rs. 50,000.")

    print("\n" + "=" * 48)
    print("           SCHOLARSHIP EVALUATION")
    print("=" * 48)
    print(f"Student Name          : {name}")
    print(f"Marks                 : {marks:.2f}%")
    print(f"Attendance            : {attendance:.2f}%")
    print(f"Monthly Family Income : Rs. {income:,.2f}")

    if not reasons:
        if marks >= 90:
            scholarship_type = "Full Scholarship"
        else:
            scholarship_type = "Partial Scholarship"
        print("Eligibility Status    : ELIGIBLE")
        print(f"Scholarship Award     : {scholarship_type}")
        print("Reason                : All eligibility conditions are met.")
    else:
        print("Eligibility Status    : NOT ELIGIBLE")
        print("Scholarship Award     : No scholarship")
        print("Reason(s):")
        for reason in reasons:
            print(f"  - {reason}")

    print("=" * 48)


if __name__ == "__main__":
    main()
