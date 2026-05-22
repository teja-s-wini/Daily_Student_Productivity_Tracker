import json

class Stud:
    def __init__(self):
        self.name=""
        self.department=""
        self.year=""
        self.subjects=[]
        self.add=[]
        self.complete=[]
        self.pending=[]
        self.category={}
   

        

    def collectdata(self):
        while True:
            self.name=input("Enter Your Name:").upper().strip()
            if not self.name.isalpha():
                print("Invalid Name")
            else:
                #print(f"Welcome!{self.name}!")
                break

        while True:
            self.department=input("Enter Your Department:").upper().strip().replace(" ","")
            if not self.department.isalpha():
                print("Invalid Department!")
            else:
                break

        while True:
            self.year=input("Enter Your Current year:")
            if not (len(self.year)==1 and self.year.isdigit() and 0<int(self.year)<5):
                print("Invalid Year!")
            else:
                break

        

        print(f"\nWelcome! {self.name}!\n")

        print("ENTER SUBJECTS OF YOUR CHOICE!\n")

        n=int(input("Enter the Number of subjects:"))

        while len(self.subjects)<n:
            
            student=input("Enter the subjects :").strip().upper()
            
            #sub=student.upper()
            
            if student not in self.subjects:
                    self.subjects.append(student)
            else:
                continue

            print(self.subjects)
            
                
            
            
        print("\nMENU:")
        while True:
           
           menu1=(input("\nEnter 1 to add tasks\nEnter 2 to view tasks\nEnter 3 to Search Task\nEnter 4 to Mark Complete\nEnter 5 to Exit:\n"))

        
           if not(len(menu1)==1 and menu1.isdigit() and 0<int(menu1)):
                    print("Invalid menu")
                    continue
    
           menu=int(menu1)

           

           if menu==1:
               
               
               
               print("ADD TASKS OF YOUR REQUIREMENTS\n")
               m=int(input("Enter the number of Tasks to be Added:"))
               ch=[]
               cy=[]
               while len(self.add)<m:
                   task=input("Add tasks:").upper().strip()
                   if task not in self.add:
                       self.add.append(task)

                
                   print(self.add)
             

                   while True:
                           cg=input("Enter 1 for Programming Lang Category\nEnter 2 for Database Category\n")
                           if not (len(cg)==1 and cg.isdigit() and 0<int(cg)<3):
                                   print("Invalid Input")
                           else:
                            break
                            
                            
                               
                   cgy=int(cg)


                   if cgy==1:
                       if task not in ch:
                                   ch.append(task)
                       self.category["Programming lang"]=ch

                           
                   elif cgy==2:
                       if task not in cy:
                           cy.append(task)
                       self.category["Database"]=cy


                   
                   if task not in self.pending and task not in self.complete:
                           self.pending.append(task)

               
                   
                   
    
                        
           elif menu==2:
               for i in range(len(self.add)):
                   print(i+1,self.add[i])

           elif menu==3:
               print("SEARCH TASKS")
               search=input("Enter task to search:").upper().strip()
               if search in self.add:
                   print(search)
                   print("task found")
               else:
                   print("Task not found!")

               

           elif menu==4:
               
               print("MARK TASKS AS COMPLETE")
               print("Tasks Pending:",self.pending)
               while True:
                   
                   complete=input("Enter completed task:").upper().strip()
                   if complete not in self.pending:
                       print("Add tasks to complete or Reenter your added task correctly")
                       break
                       
                   elif complete in self.pending:
                       self.pending.remove(complete)
                       self.complete.append(complete)
                       
                       print("\nUpdated List")
                       for i in range(len(self.pending)):
                           print(i+1,self.pending[i])
                       break
                       
                   else:
                       print("Reenter correct task")
                       
                   
           elif menu>=5:
               break
           

detail={}

file=open("Details.json","r")
detail=json.load(file)
file.close()



print("-------------STUDENT PRODUCTIVITY TRACKER!-------------")
while True:
    
    while True:
        
        username=input("LOGIN TO VIEW DETAILS or TYPE UPDATE TO UPDATE EXISTING ONES:").upper().strip()
        if not username.isalpha():
            print("Enter Your Names Correctly")
        else:
            break


    if username in detail:
        print("DETAILS:")
        
        print(detail[username])
        
    elif username not in detail:
        print("CREATE A NEW ACCOUNT/UPDATE ACCOUNT\n")
        s=Stud()
        s.collectdata()

        detail[s.name]={
            "Name":s.name,
            "Department":s.department,
            "Year":s.year,
            "Subjects":s.subjects,
            "Added Tasks":s.add,
            "Completed Tasks":s.complete,
            "Pending Tasks":s.pending,
            "Category":s.category,

        }


    

    file=open("Details.json","w")
    json.dump(detail,file,indent=4)
    file.close()


    print("ADD ANOTHER STUDENT?")
    another=input("Type yes to add another student and no to stop\n").upper().strip()
    if another=="NO":
        break
                