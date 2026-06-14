class Student:
    def __init__(self, name, student_id):
        self.__name = name
        self.__student_id = student_id

    def print_info(self):
        print("학생 정보")
        print(f"이름: {self.__name}")
        print(f"학번: {self.__student_id}")

input_name = input("학생 이름을 입력하세요: ")
input_id = input("학번을 입력하세요: ")

student = Student(input_name, input_id)
student.print_info()
