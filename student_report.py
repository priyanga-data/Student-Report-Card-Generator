
# ==========================================
# STUDENT REPORT CARD GENERATOR
# ==========================================

# Subjects list

subjects = ["Python", "SQL", "Mathematics", "English", "Power BI"]


# Function 1: Get student details

def get_student_details():

    student_id = input("Enter Student ID: ")

    student_name = input("Enter Student Name: ")

    return student_id, student_name


# Function 2: Get student marks

def get_student_marks():

    student_marks = {}

    for subject in subjects:

        while True:

            try:
                marks = int(input(f"Enter marks for {subject}: "))

                if 0 <= marks <= 100:
                    break

                print("Invalid marks! Enter marks between 0 and 100.")

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        student_marks[subject] = marks

    return student_marks


# Function 3: Calculate total, average and grade

def calculate_results(student_marks):

    total_marks = sum(student_marks.values())

    average = total_marks / len(student_marks)

    if average >= 90:
        grade = "A"

    elif average >= 80:
        grade = "B"

    elif average >= 70:
        grade = "C"

    elif average >= 60:
        grade = "D"

    else:
        grade = "F"

    return total_marks, average, grade


# Function 4: Display formatted report card

def display_report_card(student_id, student_name,
                        student_marks, total_marks,
                        average, grade):

    print("\n" + "=" * 40)

    print("       STUDENT REPORT CARD")

    print("=" * 40)

    print("\nStudent ID   :", student_id)

    print("Student Name :", student_name)

    print("\n---------- SUBJECT MARKS ----------")

    for subject, marks in student_marks.items():

        print(f"{subject:<15}: {marks}")

    print("\n" + "-" * 40)

    print("Total Marks  :", total_marks, "/ 500")

    print("Average      :", average)

    print("Grade        :", grade)

    if average >= 40:
        print("Result       : PASS")
    else:
        print("Result       : FAIL")

    print("=" * 40)


# Main program: Call all functions

while True:

    student_id, student_name = get_student_details()

    student_marks = get_student_marks()

    total_marks, average, grade = calculate_results(student_marks)

    display_report_card(student_id, student_name,
                    student_marks, total_marks,
                    average, grade)

    choice = input("\nDo You Want to add another student?(Yes/No): ")

    if choice.lower()!="yes":
        print("Thank you! Report card generation completed.")
        break