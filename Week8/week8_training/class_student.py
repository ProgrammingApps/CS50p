
class Student:
    def __init__(self, name, house, patronus):
        if not name:
            raise ValueError("Missing name")
        if house not in ["Gryffindor", "Hufflepuff", "Slyverin", "Ravenclaw"]:
            raise ValueError("House not found")
        self.name = name 
        self.house = house
        self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house} with the {self.patronus} patronus"

    def charm(self):
        match self.patronus:
            case "Dragon":
                return "🐉"
            case "Stag":
                return "🦌"
            case _:
                return "✨"

def main():
    student = get_student()
    print("Expecto Patronum!")
    print(student.charm())

def get_student():
#    student = Student()
#    student.name = input("Name: ")
#    student.house = input("House: ")
#    return student
    name = input("Name: ")
    house = input("House: ")
    patronus = input("Patronus: ")

    return Student(name, house, patronus)


if __name__ == "__main__":
    main()