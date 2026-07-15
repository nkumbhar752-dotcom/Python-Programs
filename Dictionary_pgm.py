x={}
print(x,type(x))
#add--->refvar[key]=value
x["rollno"]=101
x["name"]="ram" 
print(x)

print(x["name"])
x["name"]="sita"
print(x)

stud={
    "rollno":101,
    "name":"ram",
    "age":30,
    "sub":["math","eng","java"],
    "marks":(90,80,70)
}
print(stud)
# method
print(stud.keys())
print(stud.values())
print(stud.items())

# loops
for key in stud:
    print(key)

for values in stud.values():
    print(values)

for k,v in stud.items():
    print(k,v)    

for v in stud["sub"]:
    print(v)

for key in stud:
    if key=="sub":
            for v in stud[key]:
                print(v)

# sub--90
print(stud["age"])
print(stud["sub"][1])
print(stud["marks"][2])

for k,v in stud.items():
    print(k,v)
# sub:marks
print(len(stud["sub"]))
for i in  range(len(stud)):

# zip()--- combine multiple values and print it..
    for sv,mv in zip(stud["sub"],stud["marks"]):
        print(sv,mv)

# nested dictionary
stud={
    101:{
        "name":"ram",
        "age":30,
        "sub":["math","eng","java"],
        "marks":(90,89,77)
    },
    102:{
        "name":"Sita",
        "age":23,
        "sub":["math","eng","java"],
        "marks":(97,59,67)
    },
    103:{
        "name":"mayur",
        "age":20,
        "sub":["math","eng","java"],
        "marks":(90,99,77)
    }
}
for key in stud:
    for v in stud[key]["marks"]:
        print(v,end=" ")
    print()

for  key,details in stud.items():
    print("student Id :{key}")
    for k,v in details.items():
        print(f"{k}:{v}")
    print("=====================================")

student = {
    101:{
        "name":"Nikita",
        "age":21,
        "sub":["C","Python","Java"],
        "marks":(90,95,77)
    },
    102:{
        "name":"Shreya",
        "age":23,
        "sub":["C","Python","Java"],
        "marks":(97,59,67)
    },
    103:{
        "name":"Omkar",
        "age":20,
        "sub":["C","Python","Java"],
        "marks":(90,79,95)
    },
    104:{
        "name":"Rahul",
        "age":20,
        "sub":["C","Python","Java"],
        "marks":(50,60,95)
    },
    105:{
        "name":"Revti",
        "age":20,
        "sub":["C","Python","Java"],
        "marks":(90,80,65)
    }
}

print("1. Display All Students")
print("2. Total and Percentage by Student ID")    
print("3. Subject Topper and Lower")

choice = int(input("Enter choice : "))

match choice:

    #Display all students
    case 1:
        for sid, data in student.items():
            print("ID :", sid)
            print("Name :", data["name"])
            print("Age :", data["age"])
            print("Subjects :", data["sub"])
            print("Marks :", data["marks"])
            print()

    #Total and Percentage
    case 2:
        sid = int(input("Enter Student ID : "))

        if sid in student:
            marks = student[sid]["marks"]
            total = sum(marks)
            per = total / len(marks)

            print("Name :", student[sid]["name"])
            print("Total Marks :", total)
            print("Percentage :", per)
        else:
            print("Invalid ID")

    # 3. Subject wise Topper and Lower
    case 3:

        subjects = ["C","Python","Java"]

        for i in range(3):

            top_name = ""
            top_marks = -1

            low_name = ""
            low_marks = 100

            for sid, data in student.items():

                m = data["marks"][i]

                if m > top_marks:
                    top_marks = m
                    top_name = data["name"]

                if m < low_marks:
                    low_marks = m
                    low_name = data["name"]

            print(subjects[i])
            print("Topper :", top_name, "-", top_marks)
            print("Lower :", low_name, "-", low_marks)
            print()

    case _:
        print("Invalid Choice")
