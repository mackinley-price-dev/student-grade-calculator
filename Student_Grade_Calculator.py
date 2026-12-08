def calculate_average(assignments, midterm, final_exam):
    return round(((float(assignments) * 0.3)+ (float(midterm) * 0.3)+ (float(final_exam) * 0.4)), 2)


def determine_grade(score):
    if score > 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def grade_summary(assignments, midterm, final_exam):
    avg = calculate_average(assignments, midterm, final_exam)
    grade = determine_grade(avg)
    return f"Final Score: {avg}, Grade: {grade}"

def validate_number(number):
    try:
        if (float(number) > 100 or float(number) < 0):
            return False
    except:
        return False
    
    return True
    



def main():
    print("=== Student Grade Calculator ===")
    assignments_valid = False
    midterm_valid = False
    final_exam_valid = False

    while (assignments_valid == False or midterm_valid == False or final_exam_valid == False):
        assignments = input("Enter assignment mark: ")
        midterm = input("Enter midterm mark: ")
        final_exam = input("Enter final exam mark: ")

        assignments_valid = True
        midterm_valid = True
        final_exam_valid = True

        if (validate_number(assignments) == False):
            print("Assignment grade invalid")
            assignments_valid = False

        if (validate_number(midterm) == False):
            print("Midterm grade invalid")
            midterm_valid = False

        if (validate_number(final_exam) == False):
            print("Final exam grade invalid")
            final_exam_valid = False


    print(grade_summary(assignments, midterm, final_exam))

if __name__ == "__main__":
    main()
