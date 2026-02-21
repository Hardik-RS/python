
class InvalidAgeError(Exception):
    """Raised when the applicant's age is invalid"""
    pass

class InvalidCourseError(Exception):
    """Raised when the selected course is not available"""
    pass



def validate_age(func):
    def wrapper(self, form):
        if form.age < 17 or form.age > 30:
            raise InvalidAgeError(f"Invalid Age: {form.age}. Age must be between 17 and 30.")
        return func(self, form)
    return wrapper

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
    
        self.available_courses = ["BCA", "BSc", "BA", "BCom", "MCA"]

    
    def course_eligibility_checker(self):
        available = self.available_courses

        def check(course):
            if course not in available:
                raise InvalidCourseError(f"Course '{course}' not available! Choose from {available}")
            return True
        return check


    @validate_age
    def add_form(self, form):
        
        check_course = self.course_eligibility_checker()
        if check_course(form.course):
            self.forms.append(form)
            print(f"Form added successfully for {form.name}")


    def display_forms(self):
        print("\n--- All Admission Forms ---")
        if not self.forms:
            print("No forms available.")
        else:
            for f in self.forms:
                print(f)



if __name__ == "__main__":
    office = AdmissionOffice()

    while True:
        print("\n--- College Admission Form ---")
        name = input("Enter Name: ")
        try:
            age = int(input("Enter Age: "))
        except ValueError:
            print("Please enter a valid number for age.")
            continue

        print(f"Available Courses: {office.available_courses}")
        course = input("Enter Course Name: ").strip()

        try:
            form = AdmissionForm(name, age, course)
            office.add_form(form)

        except (InvalidAgeError, InvalidCourseError) as e:
            print("Error:", e)

 
        more = input("\nDo you want to add another form? (yes/no): ").lower()
        if more != "yes":
            break


    office.display_forms()
