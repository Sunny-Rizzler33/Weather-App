# List of Rizz ranks paired with minimum point requirements (uses str and int)
rizz_ranks = [
    ["You are a great rizzler!", 501],
    ["You are an OK rizzler.", 250],
    ["You are a bad rizzler.", 50],
    ["You are not a rizzler at all.", 0]
]

# Takes the assignment type (string) and returns the base points (integer)
def assignment_points(atype):
    if atype == "Test": return 100
    if atype == "Quiz": return 75
    if atype == "Project": return 50
    if atype == "Reading check": return 30
    if atype == "Homework": return 10
    return 0

# Takes the numerical grade (float/int) and returns bonus points based on grade tiers
def grade_points(grade):
    if grade >= 95: return 50
    if grade >= 90: return 40
    if grade >= 85: return 35
    if grade >= 80: return 25
    if grade >= 75: return 18
    if grade >= 73: return 5
    if grade > 70:  return 3
    return 0  # 70 or below

# Takes the class name (string) and returns points based on course difficulty
def class_points(cl):
    if cl == "AP Physics 1": return 1000
    if cl == "AP Chemistry": return 500
    if cl == "AP Calculus BC": return 250
    if cl == "AP US History": return 125
    if "AP " in cl: 
        return 75
    if cl == "Engineering Pathway": return 50
    if "Honors" in cl: 
        return 25
    if "CP" in cl: 
        return 15
    if cl == "Gym or Health": return 10
    if cl == "Art and Music Classes": return 5
    if cl == "Authorized Free Period": return 3
    if cl == "No Class": return 0
    return 15  # Defaults to 15 points for standard CP classes

user_name = input("Enter your name: ")
name_class = input("Enter your class: ")
type_assignment = input("Enter your assignment type: ")

while True:
    grade_input = input("Enter your grade on that assignment: ")
    try:
        # Third data type: float (allows decimal grades like 92.5)
        grade_as_number = float(grade_input)
        break
    except ValueError:
        print("\nInvalid input! Please enter a valid number next time.")

points_from_class = class_points(name_class)
points_from_assignment = assignment_points(type_assignment)
points_from_grade = grade_points(grade_as_number)

# Fourth data type check: boolean to see if user got a bonus
got_high_score = total_bonus = (grade_as_number >= 90.0)

total_points = points_from_class + points_from_assignment + points_from_grade

print(f"\n{user_name}'s Rizz Point Tracker")
print(f"Class Points: {points_from_class}")
print(f"Assignment Points: {points_from_assignment}")
print(f"Grade Points: {points_from_grade}")
print(f"Total Points: {total_points}")
print(f"High Grade Bonus Status (90%+): {got_high_score}")

print("Rizzler Evaluation:")
# Loops through the rizz_ranks list to print the matching evaluation
for rank in rizz_ranks:
    title = rank[0]
    min_points = rank[1]
    if total_points >= min_points:
        print(title)
        break
    #This checks my rizz ranks from top to bottom, then it stips because for example if i enter 600, it will print good ,ok and bad rizzler messages

print(f"{user_name}, thank you for using my program!")
print("See you again. Peace out.")
