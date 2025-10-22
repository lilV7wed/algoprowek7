# Task 1B - Student Grades Management

class Student:
    def __init__(self, name):
        # Private attributes
        self.__name = name
        self.__grades = {}  # Dictionary to store subject and score

    # Add a grade for a subject
    def add_grade(self, subject, score):
        if 0 <= score <= 100:
            self.__grades[subject] = score
            print(subject, "grade added successfully.")
        else:
            print("Score must be between 0 and 100.")

    # Calculate average score
    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        total = sum(self.__grades.values())
        average = total / len(self.__grades)
        return average

    # Show student info
    def get_info(self):
        print("Student Name:", self.__name)
        print("Average Score:", self.calculate_average())


# Example
if __name__ == "__main__":
    s1 = Student("Noor")
    s1.add_grade("Math", 90)
    s1.add_grade("English", 85)
    s1.add_grade("Science", 95)
    s1.get_info()