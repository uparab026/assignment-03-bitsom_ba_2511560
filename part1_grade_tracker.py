##TASK1
raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

for student in raw_students:

    # Clean name
    clean_name = student["name"].strip().title()

    # Convert roll number to integer
    roll_no = int(student["roll"])

    # Convert marks string to list of integers
    marks_list = student["marks_str"].split(", ")
    marks_list = [int(m) for m in marks_list]

    # Validate name
    valid = True
    for part in clean_name.split():
        if not part.isalpha():
            valid = False
            break

    # Print validation result
    if valid:
        print(f"{clean_name} → ✓ Valid name")
    else:
        print(f"{clean_name} → ✗ Invalid name")

    # Print formatted profile
    print("=" * 32)
    print(f"Student : {clean_name}")
    print(f"Roll No : {roll_no}")
    print(f"Marks   : {marks_list}")
    print("=" * 32)


## Find and print details for roll number 103
for student in raw_students:
    if int(student["roll"]) == 103:
        name = student["name"].strip().title()
        print(name.upper())
        print(name.lower())

##TASK2
# Given data
student_name = "Ayesha Sharma"
subjects = ["Math", "Physics", "CS", "English", "Chemistry"]
marks = [88, 72, 95, 60, 78]

print("\n--- Subject-wise Performance ---")

# Loop through subjects and marks together
for subject, score in zip(subjects, marks):

    # Assign grade based on score
    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    else:
        grade = "F"

    print(f"{subject}: {score} ({grade})")


# ---- Calculations ----
total_marks = sum(marks)
average_marks = total_marks / len(marks)

print("\nTotal Marks:", total_marks)
print("Average Marks:", round(average_marks, 2))


# Highest scoring subject
highest_score = max(marks)
highest_index = marks.index(highest_score)
print("Highest:", subjects[highest_index], "-", highest_score)


# Lowest scoring subject
lowest_score = min(marks)
lowest_index = marks.index(lowest_score)
print("Lowest:", subjects[lowest_index], "-", lowest_score)


# ---- Marks Entry System ----
print("\n--- Add New Subjects (type 'done' to stop) ---")

added_count = 0

while True:
    new_subject = input("Enter subject name: ")

    # Stop condition
    if new_subject.lower() == "done":
        break

    try:
        new_marks = int(input("Enter marks (0-100): "))

        # Validate range
        if 0 <= new_marks <= 100:
            subjects.append(new_subject)
            marks.append(new_marks)
            added_count += 1
        else:
            print("⚠ Marks must be between 0 and 100")

    except:
        print("⚠ Invalid input! Please enter a number.")


# ---- Final Output ----
print("\nNew subjects added:", added_count)

updated_average = sum(marks) / len(marks)
print("Updated Average:", round(updated_average, 2))

##TASK3
# Given class data
class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print("\n--- Class Performance Report ---")
print("Name              | Average | Status")
print("----------------------------------------")

# Counters
pass_count = 0
fail_count = 0

# For topper and class average
highest_avg = 0
topper_name = ""
all_averages = []

# Loop through each student
for name, marks in class_data:

    # Calculate average
    avg = sum(marks) / len(marks)
    avg = round(avg, 2)

    # Store for class average
    all_averages.append(avg)

    # Pass/Fail condition
    if avg >= 60:
        status = "Pass"
        pass_count += 1
    else:
        status = "Fail"
        fail_count += 1

    # Check for topper
    if avg > highest_avg:
        highest_avg = avg
        topper_name = name

    # Print formatted row
    print(f"{name:<18} | {avg:^7} | {status}")


# ---- Summary ----
print("\nSummary:")
print("Passed:", pass_count)
print("Failed:", fail_count)

print("Topper:", topper_name, "-", highest_avg)

# Class average
class_avg = sum(all_averages) / len(all_averages)
print("Class Average:", round(class_avg, 2))

##TASK4
# Given essay
essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "

print("\n--- String Manipulation Output ---")

# Step 1: Remove leading and trailing spaces
processed_text = essay.strip()
print("\n1. Cleaned Essay:")
print(processed_text)

# Step 2: Convert to Title Case
title_case = processed_text.title()
print("\n2. Title Case:")
print(title_case)

# Step 3: Count occurrences of 'python'
count_python = processed_text.count("python")
print("\n3. Count of 'python':", count_python)

# Step 4: Replace 'python' with 'Python 🐍'
replaced_text = processed_text.replace("python", "Python 🐍")
print("\n4. After Replacement:")
print(replaced_text)

# Step 5: Split into sentences
sentences = processed_text.split(". ")
print("\n5. Sentences List:")
print(sentences)

# Step 6: Print numbered sentences properly
print("\n6. Numbered Sentences:")
for i, sentence in enumerate(sentences, 1):

    # Ensure sentence ends with a period
    if not sentence.endswith("."):
        sentence += "."

    print(f"{i}. {sentence}")


