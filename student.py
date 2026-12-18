students = {}
def add_stu():
    roll = int(input("Enter your roll number : "))
    if roll in students:
        print("student exsist already")
        return
    name = input("Enter Your Name :")

    marks = []
    print("Enter marks of 5 subjects")
    for i in range(1,6):
        m = int(input(f"students{i} : "))
        marks.append(m)

    students[roll] = {
        'name' : name,
        'marks':marks,
    }
    print("Data  saved sucsussfully")


def view_stu():
     if len(students) == 0:
         print("No Data Availible")   
         return
     print('\n-----------Student List ---------')
     for stu_id,stu_value in students.items():
         total = sum(stu_value['marks'])
         pr = total/len(stu_value['marks'])
         print('student roll',stu_id)
         print('student Name',stu_value['name'])
         print('student marks',stu_value['marks'])
         print('student Total',total)
         print('student percentage',pr)

def dlt_student():
    roll = int(input("Enter your Roll Number : "))
    if roll not in students:
        print("This roll number is not avalible")
    print("\n--------Student Details-------")
    print('\n Student name : ', students[roll] ['name'])

    confirm = input(
        'Are you Sure want to Delete ? (yes / no)'
    ).lower()
    if confirm == 'yes':
        del students[roll]
        print('Student delete Succssfully')
    else:
        print("Delete Cancled")
        return
def main():
    while True:
     print('\n---------------------Stuenet Management System-------------\n')
     print('1. Add Student \n 2. View \n 3. Delete \n 4.Exit')
     choice = int(input('Enter you Choice'))
     if choice == 1:
         add_stu()
     elif choice == 2:
         view_stu()
     elif choice == 3:
         dlt_student()
     elif choice == 4:
         print('Thanyou for using this portal')
         break
     else:
         print('invalid Number')
         return
main()
         



     