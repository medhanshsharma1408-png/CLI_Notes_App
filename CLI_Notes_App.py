# BASIC CLI NOTES APP

import json
import os

class Command_result:
    def __init__(self):
        self.filename="NOTES.json"
        if os.path.exists(self.filename):
            with open(self.filename,"r") as file:
                self.notes=json.load(file)
        else:
            self.notes=[]
    
    def Save(self):
        with open(self.filename,"w") as file:
            json.dump(self.notes,file,indent=4)

    def Add(self):
        update=(input("Enter your note:"))
        self.notes.append(update)
        choice=input("Do you want to add more notes:").lower()
        while choice not in ["yes", "no","y","n"]:
            choice=input("Choose between 'Yes' or 'No' (or Y/N):").lower()
        while choice in ["yes", "y"]:
            update=(input("Enter your notes:"))
            self.notes.append(update)
            choice=input("Do you want to add more notes:").lower()
        print("Notes Saved Succesfully.\n")
        self.Save()
    
    def Delete(self):
        while True:
            if self.notes==[]:
                print("There are no notes in the app.")
                break
            else:
                try:
                    while True:
                        choice=int(input("Enter the index of the note you want to delete: "))
                        self.notes.pop(choice)
                        print("Note Deleted Successfully.")
                        self.Save()
                        delete_more=input("Do you want to delete another note? ").lower()
                        if delete_more not in ["yes","no","y","n"]:
                            print("Enter a valid choice ('Yes' or 'No' or Y/N).")
                        else:
                            if delete_more in ["no","n"]:
                                break
                    break 
                except ValueError:
                    print("The index cannot be a spl character or alphabet.")
                except IndexError:
                    print("Enter a valid index no. ")
                

    
    def View(self):
        if self.notes==[]:
                print("There are no notes in the app.")
        else:
            print("Following are the available notes:\n")
            for index, view in enumerate(self.notes):
                print(index,view)

class User:
    def __init__(self):
        self.obj=Command_result()
    
    def User_actions(self):
        while True:
            command=input("Enter the action you want to commit.\nDo you want to add, delete or view notes: ").lower()
            while command not in ["add","delete","view"]:
                command=input("Enter a valid choice (add,delete,view): ").lower()
            if command=="add":
                self.obj.Add()
            elif command=="delete":
                self.obj.View()
                self.obj.Delete()
            else:
                self.obj.View()
            choice=input("Do you want to commit another action? ").lower()
            while choice not in ["yes", "no","y","n"]:
                choice=input("Choose between 'Yes' or 'No' (or Y/N):").lower()
            if choice in ["no","n"]:
                break

        
g=User()
g.User_actions()
