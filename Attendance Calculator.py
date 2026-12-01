import json
import os
import math
from datetime import date

FILE_NAME = "attendance_data.json"


# ==========================================
# 1. DATA MANAGEMENT
# ==========================================

def load_data():

    if os.path.exists(FILE_NAME):

        with open(FILE_NAME, "r") as file:
            return json.load(file)

    return {"subjects": {}}


def save_data(data):

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)


# ==========================================
# 2. INPUT VALIDATION
# ==========================================

def get_number(message, minimum=0):

    while True:

        try:
            number = int(input(message))

            if number >= minimum:
                return number

            print("Enter a number greater than or equal to", minimum)

        except ValueError:
            print("Please enter a valid number!")


# ==========================================
# 3. ADD SUBJECT
# ==========================================

def add_subject(data):

    name = input("Enter subject name: ").strip()

    if not name:
        print("Subject name cannot be empty!")
        return

    if name in data["subjects"]:
        print("Subject already exists!")
        return

    threshold = float(input("Enter attendance threshold (e.g. 75): "))

    if threshold <= 0 or threshold > 100:
        print("Invalid threshold!")
        return

    data["subjects"][name] = {
        "attended": 0,
        "total": 0,
        "threshold": threshold,
        "history": []
    }

    save_data(data)

    print("Subject added successfully!")


# ==========================================
# 4. MARK ATTENDANCE
# ==========================================

def mark_attendance(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    print("\n1. Present")
    print("2. Absent")

    choice = input("Enter choice: ")

    if choice == "1":
        status = "Present"

    elif choice == "2":
        status = "Absent"

    else:
        print("Invalid choice!")
        return

    today = str(date.today())

    subject["total"] += 1

    if status == "Present":
        subject["attended"] += 1

    subject["history"].append({
        "date": today,
        "status": status
    })

    save_data(data)

    print("Attendance recorded successfully!")


# ==========================================
# 5. ATTENDANCE CALCULATOR
# ==========================================

def calculate_percentage(attended, total):

    if total == 0:
        return 0

    return (attended / total) * 100


# ==========================================
# 6. SUBJECT REPORT
# ==========================================

def subject_report(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    attended = subject["attended"]
    total = subject["total"]
    threshold = subject["threshold"]

    percentage = calculate_percentage(attended, total)

    print("\n========== SUBJECT REPORT ==========")

    print("Subject:", name)
    print("Classes attended:", attended)
    print("Total classes:", total)
    print("Classes missed:", total - attended)

    print("Attendance:", round(percentage, 2), "%")
    print("Required threshold:", threshold, "%")

    if total == 0:
        print("Status: No attendance recorded")

    elif percentage >= threshold:
        print("Status: SAFE")

    else:
        print("Status: LOW ATTENDANCE")

    print("====================================")


# ==========================================
# 7. OVERALL ATTENDANCE
# ==========================================

def overall_report(data):

    total_classes = 0
    attended_classes = 0

    print("\n========== OVERALL REPORT ==========")

    if not data["subjects"]:
        print("No subjects available.")
        return

    for name, subject in data["subjects"].items():

        attended = subject["attended"]
        total = subject["total"]

        percentage = calculate_percentage(attended, total)

        total_classes += total
        attended_classes += attended

        print(name, ":", round(percentage, 2), "%")

    overall = calculate_percentage(
        attended_classes,
        total_classes
    )

    print("------------------------------------")
    print("Total classes:", total_classes)
    print("Attended classes:", attended_classes)
    print("Overall attendance:", round(overall, 2), "%")

    print("====================================")


# ==========================================
# 8. BUNK CALCULATOR
# ==========================================

def bunk_calculator(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    attended = subject["attended"]
    total = subject["total"]

    threshold = subject["threshold"] / 100

    if total == 0:
        print("No attendance data available!")
        return

    percentage = attended / total

    if percentage < threshold:
        print("You are already below the threshold!")
        return

    bunk = math.floor(attended / threshold - total)

    print("\nCurrent attendance:", round(percentage * 100, 2), "%")
    print("Maximum classes you can miss:", max(0, bunk))


# ==========================================
# 9. RECOVERY CALCULATOR
# ==========================================

def recovery_calculator(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    attended = subject["attended"]
    total = subject["total"]

    threshold = subject["threshold"] / 100

    if total == 0:
        print("No attendance data available!")
        return

    if attended / total >= threshold:
        print("You have already reached your threshold!")
        return

    required = math.ceil(
        (threshold * total - attended) / (1 - threshold)
    )

    print("Current attendance:",
          round(attended / total * 100, 2), "%")

    print("You must attend the next", required,
          "consecutive classes to reach your threshold.")


# ==========================================
# 10. SEMESTER PREDICTOR
# ==========================================

def semester_predictor(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    attended = subject["attended"]
    total = subject["total"]

    threshold = subject["threshold"] / 100

    remaining = get_number(
        "Expected remaining classes: "
    )

    if total + remaining == 0:
        print("No classes available for prediction!")
        return

    required = math.ceil(
        threshold * (total + remaining) - attended
    )

    required = max(0, required)

    print("\n========== SEMESTER PREDICTION ==========")

    print("Current attendance:",
          round(calculate_percentage(attended, total), 2), "%")

    print("Remaining classes:", remaining)
    print("Classes you must attend:", required)

    if required > remaining:

        print("WARNING: Reaching the threshold is impossible")
        print("Even if you attend every remaining class.")

    else:

        can_miss = remaining - required

        print("Maximum future classes you can miss:", can_miss)
        print("Prediction: THRESHOLD ACHIEVABLE")

    print("=========================================")


# ==========================================
# 11. ATTENDANCE HISTORY
# ==========================================

def show_history(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    history = data["subjects"][name]["history"]

    print("\n========== ATTENDANCE HISTORY ==========")

    if not history:
        print("No records available.")

    else:

        for record in history:

            print(
                record["date"],
                "-",
                record["status"]
            )

    print("========================================")


# ==========================================
# 12. UNDO LAST ATTENDANCE
# ==========================================

def undo_attendance(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    subject = data["subjects"][name]

    if not subject["history"]:
        print("No attendance records to undo!")
        return

    last_record = subject["history"].pop()

    subject["total"] -= 1

    if last_record["status"] == "Present":
        subject["attended"] -= 1

    save_data(data)

    print("Last attendance record removed!")


# ==========================================
# 13. DELETE SUBJECT
# ==========================================

def delete_subject(data):

    name = input("Enter subject name: ").strip()

    if name not in data["subjects"]:
        print("Subject not found!")
        return

    confirm = input(
        "Are you sure? This will delete all its records (Y/N): "
    ).upper()

    if confirm == "Y":

        del data["subjects"][name]

        save_data(data)

        print("Subject deleted successfully!")

    else:
        print("Deletion cancelled.")


# ==========================================
# 14. MAIN MENU
# ==========================================

def main():

    data = load_data()

    while True:

        print("\n================================")
        print("     SMART ATTENDANCE MANAGER")
        print("================================")

        print("1. Add Subject")
        print("2. Mark Attendance")
        print("3. Subject Report")
        print("4. Overall Attendance")
        print("5. Bunk Calculator")
        print("6. Recovery Calculator")
        print("7. Semester Predictor")
        print("8. View Attendance History")
        print("9. Undo Last Attendance")
        print("10. Delete Subject")
        print("11. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_subject(data)

        elif choice == "2":
            mark_attendance(data)

        elif choice == "3":
            subject_report(data)

        elif choice == "4":
            overall_report(data)

        elif choice == "5":
            bunk_calculator(data)

        elif choice == "6":
            recovery_calculator(data)

        elif choice == "7":
            semester_predictor(data)

        elif choice == "8":
            show_history(data)

        elif choice == "9":
            undo_attendance(data)

        elif choice == "10":
            delete_subject(data)

        elif choice == "11":
            save_data(data)
            print("Data saved. Goodbye!")
            break

        else:
            print("Invalid choice!")


# ==========================================
# START PROGRAM
# ==========================================

main()