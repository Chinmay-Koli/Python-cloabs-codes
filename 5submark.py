# Function to calculate grade based on average marks
def calculate_grade(average_marks):
    if average_marks >= 90:
        return "A+"
    elif average_marks >= 80:
        return "A"
    elif average_marks >= 70:
        return "B"
    elif average_marks >= 60:
        return "C"
    elif average_marks >= 50:
        return "D"
    else:
        return "F"

# Get marks of 5 subjects from the user
marks = []
for i in range(5):
    subject_marks = float(input(f"Enter marks for subject {i+1}: "))
    marks.append(subject_marks)

# Calculate average marks
average_marks = sum(marks) / len(marks)

# Calculate grade
grade = calculate_grade(average_marks)

# Display the grade
print("Average Marks:", average_marks)
print("Grade:", grade)
