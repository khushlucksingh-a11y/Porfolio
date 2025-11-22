# Report Card Generator

def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B+"
    elif percentage >= 60:
        return "B"
    elif percentage >= 50:
        return "C"
    else:
        return "F"

def generate_report_card():
    print("------ Student Report Card Generator ------")
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    num_subjects = int(input("Enter number of subjects: "))

    subjects = {}
    for i in range(num_subjects):
        subject = input(f"Enter name of subject {i+1}: ")
        marks = float(input(f"Enter marks for {subject} (out of 100): "))
        subjects[subject] = marks

    total_marks = sum(subjects.values())
    percentage = total_marks / num_subjects
    grade = calculate_grade(percentage)

    # Display result
    print("\n--- REPORT CARD ---")
    print(f"Name: {name}")
    print(f"Roll No: {roll}")
    for subject, marks in subjects.items():
        print(f"{subject}: {marks}")
    print(f"Total Marks: {total_marks} / {num_subjects*100}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")

    # Save to file
    with open("report_card.txt", "a") as f:
        f.write("\n--- REPORT CARD ---\n")
        f.write(f"Name: {name}\n")
        f.write(f"Roll No: {roll}\n")
        for subject, marks in subjects.items():
            f.write(f"{subject}: {marks}\n")
        f.write(f"Total Marks: {total_marks} / {num_subjects*100}\n")
        f.write(f"Percentage: {percentage:.2f}%\n")
        f.write(f"Grade: {grade}\n")
        f.write("-" * 25 + "\n")

# Run the program
generate_report_card()
