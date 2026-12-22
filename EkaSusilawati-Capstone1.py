# DATA NILAI SISWA

studentData = [{'idNumber' : '2026001', 'Name' : 'Sari', 'Class' : '10A', 'Subject' : 'Mathematics', 'Score' : 95},
             {'idNumber' : '2026002', 'Name' : 'Budi', 'Class' : '10A', 'Subject' : 'Chemistry', 'Score' : 80},
             {'idNumber' : '2026003', 'Name' : 'Nisa', 'Class' : '10A', 'Subject' : 'Mathematics', 'Score' : 90},
             {'idNumber' : '2026004', 'Name' : 'Anton', 'Class' : '10A', 'Subject' : 'Mathematics', 'Score' : 70},
             {'idNumber' : '2026005', 'Name' : 'Sarah', 'Class' : '10A', 'Subject' : 'Chemistry', 'Score' : 65},
             {'idNumber' : '2026006', 'Name' : 'Irfan', 'Class' : '10B', 'Subject' : 'Chemistry', 'Score' : 50},
             {'idNumber' : '2026007', 'Name' : 'Tiara', 'Class' : '10B', 'Subject' : 'Chemistry', 'Score' : 85},
             {'idNumber' : '2026008', 'Name' : 'Bobby', 'Class' : '10B', 'Subject' : 'Mathematics', 'Score' : 80},
             {'idNumber' : '2026009', 'Name' : 'Rahma', 'Class' : '10B', 'Subject' : 'Mathematics', 'Score' : 75},
             {'idNumber' : '2026010', 'Name' : 'Ihsan', 'Class' : '10B', 'Subject' : 'Chemistry', 'Score' : 75},]

def studentStatus (score) : 
    if score >= 70 : 
        return "Passed"
    else : 
        return "Failed" 

# 1. Displaying Student Data

def readMenu () :
    while True : 
        print('''Student Score Data
        
        Read Menu Options : 
        1. Display All Student Data
        2. Display Student Data based on ID Number
        3. Display Student Data (Passed or Failed)
        4. Return to Main Menu''')
        print()
        readMenu = int(input("Please input the Read Menu option : "))
        if readMenu == 1 :
            if len(studentData) > 0 : 
                print("Student Score Data")
                print()
                print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15}')
                for i in studentData :
                    print(f'{i["idNumber"]:<15} | {i["Name"]:<15} | {i["Class"]:<15} | {i["Subject"]:<15} | {i["Score"]:<15}')
            else : 
                print("Data does not exist")
        elif readMenu == 2 :
            if len(studentData) > 0 :           
                while True : 
                    idNumber = input("Please input ID Number : ")
                    if len(idNumber) == 7 and idNumber[0:4] == "2026" and idNumber.isdigit() : 
                        for i in studentData :
                            if i["idNumber"] == idNumber :
                                print("Student Score Data")
                                print()
                                print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15}')                       
                                print(f'{i["idNumber"]:<15} | {i["Name"]:<15} | {i["Class"]:<15} | {i["Subject"]:<15} | {i["Score"]:<15}')
                                break
                        else : 
                            print("Data does not exist")
                        break
                    else : 
                        print("Invalid ID Number. ID Number must has 7 numbers and starts with 2026")
            else : 
                print("Data does not exist")
        elif readMenu == 3 :
            if len(studentData) > 0 :
                chooseStatus = input("Input status : ").title()
                if chooseStatus in ["Passed", "Failed"] :
                    print(f"Student Score Data {chooseStatus}")
                    print()
                    print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15} | {"Status":<15}')
                    for i in studentData :
                        status = studentStatus(i["Score"])
                        if status == chooseStatus :
                            print(f'{i["idNumber"]:<15} | {i["Name"]:<15} | {i["Class"]:<15} | {i["Subject"]:<15} | {i["Score"]:<15} | {status:<15}')
                else :
                    print("Invalid status. Choose between passed and failed")
            else :
                print("Data does not exist") 
        elif readMenu == 4 : 
            break
        else :
            print("Invalid menu code. Please input no 1-4")

# Adding Student Data

def createMenu() :
    while True :
        print('''\nStudent Score Data

Create Menu Options :
1. Add Student Data
2. Return to Main Menu''')
        print()
        createMenu = int(input("Please input the Create Menu option : "))
        if createMenu == 1 :
            numberInput = input("Please input the number of students data to be added : ")
            if not numberInput.isdigit() or int(numberInput) <= 0 :
                print("Input was wrong. Please input minimal 1")
                continue
            number = int(numberInput)
            daftarID = []
            confirmation = ""
            for order in range(1, number + 1) :
                print(f"Input Student Data {order} from {number}")
                while True :
                    idNumber = input("Please input ID Number : ")
                    if len(idNumber) == 7 and idNumber[0:4] == "2026" and idNumber.isdigit() :
                        daftarID = []
                        for i in studentData :
                            daftarID.append(i["idNumber"])
                        if idNumber in daftarID :
                            print("Data already exists")
                            break
                        else :
                            name = input("Please input name : ")
                            studentClass = input("Please input class : ")
                            subject = input("Please input subject : ")
                            while True :
                                score = input("Please input score : ")
                                if score.isdigit() :
                                    score = int(score)
                                    if 0 <= score <= 100 :
                                        break
                                    else :
                                        print("Invalid score. Score must be between 0 and 100")
                                else :
                                    print("Invalid score. Score must be in numbers")
                            print("New Student Score Data")
                            print()
                            print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15}')
                            print(f'{idNumber:<15} | {name:<15} | {studentClass:<15} | {subject:<15} | {score:<15}')
                            confirmation = input("Save Data? ").lower()
                            if confirmation == "yes" :
                                studentData.append({
                                    "idNumber" : idNumber,
                                    "Name" : name,
                                    "Class" : studentClass,
                                    "Subject" : subject,
                                    "Score" : score
                                })
                                print("Data successfully saved")
                            else :
                                print("Data not saved")
                            break
                    else :
                        print("Invalid ID Number. ID Number must has 7 numbers and starts with 2026")

                if idNumber in daftarID or confirmation != "yes" :
                    break

        elif createMenu == 2 :
            break
        else :
            print("Invalid menu code. Please input no 1-2")
def updateMenu () :
    while True : 
        print('''Student Score Data
    
        Update Menu Options : 
        1. Update Student Data
        2. Return to Main Menu''')
        print()
        updateMenu = int(input("Please input the Update Menu Option : "))     
        if updateMenu == 1 :
            if len(studentData) > 0 : 
                    idNumber = input("Please input ID Number : ")
                    if len(idNumber) == 7 and idNumber[0:4] == "2026" and idNumber.isdigit() :
                        for i in studentData :
                            if i["idNumber"] == idNumber :
                                status = studentStatus(i["Score"])
                                print("Student Data")
                                print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15} | {"Status":<15}')
                                print(f'{i["idNumber"]:<15} | {i["Name"]:<15} | {i["Class"]:<15} | {i["Subject"]:<15} | {i["Score"]:<15} | {status:<15}')
                                print()
                                update = input("Are you sure to update this data ? : ").lower()
                                if update == "yes" :
                                    print('''Input column choice :
                                    1. Name
                                    2. Class
                                    3. Subject
                                    4. Score
                                    5. Update All Data''')
                                    chooseColumn = int(input("Choose column 1-5 : "))

                                    if chooseColumn == 1 :
                                        newName = input("Please input New Name : ").title()
                                        confirmation = input(f"Change name from '{i['Name']}' to '{newName}'? : ").lower()
                                        if confirmation == "yes" :
                                            i["Name"] = newName
                                            print("Data has been updated")
                                        else :
                                            print("Update cancelled")

                                    elif chooseColumn == 2 :
                                        newClass = input("Please input new class : ").upper()
                                        confirmation = input(f"Change class from '{i['Class']}' to '{newClass}'? : ").lower()
                                        if confirmation == "yes" :
                                            i["Class"] = newClass
                                            print("Data has been updated")
                                        else :
                                            print("Update cancelled")

                                    elif chooseColumn == 3 :
                                        newSubject = input("Please input new subject : ").title()
                                        confirmation = input(f"Change subject from '{i['Subject']}' to '{newSubject}'? : ").lower()
                                        if confirmation == "yes" :
                                            i["Subject"] = newSubject
                                            print("Data has been updated")
                                        else :
                                            print("Update cancelled")

                                    elif chooseColumn == 4 :
                                        while True :
                                            newScore = input("Please input new score : ")
                                            if newScore.isdigit() and 0 <= int(newScore) <= 100 :
                                                newScore = int(newScore)
                                                break
                                            else :
                                                print("Invalid score. Score must be between 0 and 100")
                                        newStatus = studentStatus(newScore)
                                        print(f"Score {i['Score']} ({status}) -> {newScore} ({newStatus})")
                                        confirmation = input("Are you sure to update this score ? : ").lower()
                                        if confirmation == "yes" :
                                            i["Score"] = newScore
                                            print("Data has been updated")
                                        else :
                                            print("Update cancelled")
                                    elif chooseColumn == 5 :
                                        newName = input("Please input new name : ").title()
                                        newClass = input("Please input new class : ").upper()
                                        newSubject = input("Please input new subject : ").title()
                                        while True :
                                            newScore = input("Please input new score : ")
                                            if newScore.isdigit() and 0 <= int(newScore) <= 100 :
                                                newScore = int(newScore)
                                                break
                                            else :
                                                print("Invalid score. Score must be between 0 and 100")
                                        newStatus = studentStatus(newScore)
                                        print("Updated Data :")
                                        print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15} | {"Status":<15}')
                                        print(f'{i["idNumber"]:<15} | {newName:<15} | {newClass:<15} | {newSubject:<15} | {newScore:<15} | {newStatus:<15}')
                                        print()
                                        confirmation = input("Are you sure to change all of this data : ").lower()
                                        if confirmation == "yes" :
                                            i["Name"] = newName
                                            i["Class"] = newClass
                                            i["Subject"] = newSubject
                                            i["Score"] = newScore
                                            print("All data has been updated")
                                        else :
                                            print("Update cancelled")
                                    else :
                                        print("Invalid column choice")
                                else :
                                    print("Data update cancelled")
                                break
                        else :
                            print("Data does not exist")
                    else :
                        print("Invalid ID Number. ID Number must has 7 numbers and starts with 2026")
            else :
                print("Data does not exist")

        elif updateMenu == 2 :
            break
        else :
            print("Invalid menu code. Please input no 1-2")
def deleteMenu() :
    while True :
        print('''Student Score Data

Delete Menu Option :
1. Delete Student Data
2. Return to Main Menu''')
        print()
        deleteMenu = int(input("Please input the Delete Menu Option : "))
        if deleteMenu == 1 :
            if len(studentData) > 0 :
                idNumber = input("Please input ID Number : ")
                if len(idNumber) == 7 and idNumber[0:4] == "2026" and idNumber.isdigit() :
                    for i in studentData :
                        if i["idNumber"] == idNumber :
                            status = studentStatus(i["Score"])
                            print("Student Score Data")
                            print(f'{"ID Number":<15} | {"Name":<15} | {"Class":<15} | {"Subject":<15} | {"Score":<15} | {"Status":<15}')
                            print(f'{i["idNumber"]:<15} | {i["Name"]:<15} | {i["Class"]:<15} | {i["Subject"]:<15} | {i["Score"]:<15} | {status:<15}')
                            print()
                            print('''Delete Option Menu :
                            1. Delete This Student Only
                            2. Delete All Students in the Same Class''')
                            deleteOpt = int(input("Please input delete option : "))
                            if deleteOpt == 1 :
                                confirmation = input("Are you sure to delete the data ? : ").lower()
                                if confirmation == "yes" :
                                    studentData.remove(i)
                                    print("Data has been deleted")
                                else :
                                    print("Data cancelled")
                            elif deleteOpt == 2 :
                                deleteClass = i["Class"]
                                confirmation = input(f"Delete all students in class {deleteClass}? : ").lower()
                                if confirmation == "yes" :
                                    newData = []
                                    for i in studentData :
                                        if i["Class"] != deleteClass :
                                            newData.append(i)
                                    studentData.clear()
                                    studentData.extend(newData)
                                    print(f"All students in class {deleteClass} already deleted")
                                else :
                                    print("Data cancelled")
                            else :
                                print("Invalid deletion option")
                            break
                    else :
                        print("Data does not exist")
                else :
                    print("Invalid ID Number. Format must be 7 digits starting with 2026")
            else :
                print("Data does not exist")
        elif deleteMenu == 2 :
            break
        else :
            print("Invalid menu code. Please input no 1-2")   
def mainMenu () :
    while True :
        print('''Welcome to Student Score Data
        
        Menu Options : 
        1. Display Student Data
        2. Add Student Data
        3. Update Student Data
        4. Delete Student Data
        5. Exit Program''')
        print()
        menu = int(input("Please input the Menu options : "))
        if menu == 1 :
            readMenu()
        elif menu == 2 : 
            createMenu()
        elif menu == 3 : 
            updateMenu()
        elif menu == 4 : 
            deleteMenu()
        elif menu == 5 : 
            print("Thank you")
            break
        else : 
            print("Invalid menu. Please choose no 1-5")

mainMenu()