
class InvalidAgeException(Exception):
    pass

class InvalidCourseException(Exception):
    pass

def validate_age(func):
    def wrapper(self, form):
        if form.age < 17 or form.age > 35:
            raise InvalidAgeException(f"Invalid age {form.age}. Age must be between 17 and 35.")
        return func(self, form)
    return wrapper

def course_eligibility_checker():
    allowed_courses = ["BCA", "BBA", "BCOM", "BA", "BSC"]

    def check(course):
        if course not in allowed_courses:
            raise InvalidCourseException(f"'{course}' is not an eligible course.")
        return True

    return check



class AdmissionForm:
    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Course: {self.course}"



class AdmissionOffice:
    def __init__(self):
        self.forms = []
        self.check_course = course_eligibility_checker()  # closure

    @validate_age
    def add_form(self, form):
        self.check_course(form.course)  # closure used here
        self.forms.append(form)
        print("Form added successfully!")

    def display_all(self):
        if not self.forms:
            print("No admission forms available.")
            return
        for f in self.forms:
            print(f)
        print("-----------------------------------")


# --------------------- MAIN PROGRAM (DEMO) ---------------------

if __name__ == "__main__":
    office = AdmissionOffice()

    while True:
        print("\n----- College Admission System -----")
        print("1. Add New Form")
        print("2. Display All Forms")
        print("3. Exit")

        choice = input("Enter choice: ")

        try:
            if choice == "1":
                name = input("Enter name: ")
                age = int(input("Enter age: "))
                course = input("Enter course (BCA/BBA/BCOM/BA/BSC): ").upper()

                form = AdmissionForm(name, age, course)
                office.add_form(form)

            elif choice == "2":
                office.display_all()

            elif choice == "3":
                print("Exiting...")
                break

            else:
                print("Invalid choice.")

        except (InvalidAgeException, InvalidCourseException) as e:
            print("Error:", e)

        except ValueError:
            print("Age must be a number.")

