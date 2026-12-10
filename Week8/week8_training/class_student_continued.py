
class Student:
    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Slyverin", "Ravenclaw"]:
            raise ValueError("House not found")
        self.name = name 
        self.house = house

    def __str__(self):
        return f"{self.name} from {self.house}"


def main():
    student = get_student()
    print(student)


def get_student():
#    student = Student()
#    student.name = input("Name: ")
#    student.house = input("House: ")
#    return student
    name = input("Name: ")
    house = input("House: ")


    return Student(name, house)


if __name__ == "__main__":
    main()