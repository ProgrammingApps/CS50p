def main():
    student = get_student()
#    if student[0] == "Josh":
#        student[1] = "Slyverin"
    if student["name"] == "Josh":
        student["house"] = "Slyverin"
    print(f"{student['name']} from {student['house']}")

def get_student():
#    student = {}
#    student["name"] = input("Name: ")
#    student["house"] = input("House: ")
#    return student
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}    



#    student = input("Name: ")
#    house = input("House: ")
#    return [student, house] #returns a tuple (when it was (student, house)) one value with two things inside it. [] - list, () - tuple (not technically required but good practice).




if __name__ == "__main__":
    main()