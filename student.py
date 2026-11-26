def calculate_result(name, marks):
    total = sum(marks)
    percentage = total / 5

    if all(mark >= 35 for mark in marks):
        result = "Pass"
    else:
        result = "Fail"

    return total, percentage, result


if __name__ == "__main__":
    name = input("Enter student name: ")
    marks = []

    for i in range(5):
        mark = float(input(f"Enter marks for subject {i+1}: "))
        marks.append(mark)

    total, percentage, result = calculate_result(name, marks)

    print("\nStudent Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Percentage:", percentage, "%")
    print("Result:", result)