import os
from utilities import alert

def name_update_fore(name):
    foreName = input("Please Enter Forename:")
    newName = name.set_forename(foreName)
    alert(f"Forename Changed to {newName}")

def name_update_sur(name):
    newSurname = input("Please Enter Surname:")
    newName = name.set_surname(newSurname)
    alert(f"Surname Changed to {newName}")