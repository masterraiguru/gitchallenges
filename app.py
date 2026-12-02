marks = int(input("Enter your marks (0-100): "))

# Outer condition: Check if marks are valid
if 0 <= marks <= 100:
    # Inner condition: Determine grade based on score
    if marks >= 90:
        print("Grade: A (Excellent)")
    elif marks >= 75:
        print("Grade: B (Good)")
    elif marks >= 50:
        print("Grade: C (Pass)")
    else:
        print("Grade: F (Fail)")
else:
    print("Invalid input. Please enter marks between 0 and 100.")
