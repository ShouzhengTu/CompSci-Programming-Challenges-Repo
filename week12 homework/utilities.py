import os

def alert(text):
    print(len(text)*"-")
    print(text)
    print(len(text)*"-")

def proceed():
    alert(f"Proceed?")
    input()
    os.system("clear")
    

def selection(page):
    import main_menu
    import profile_management
    import finance_menu
    try:
        choice = int(input())
    except ValueError:
        print("Oops...invalid value")
        proceed()
        if page == "Menu":
            main_menu.Main_menu_ui()
        elif page == "Stock":
            finance_menu.stock_menu_ui()
        elif page == "Profile":
            profile_management.profile_management_menu_ui()
        return selection(page)
    return choice

def set_amount():
    try:
        alert("Please Enter The Amount")
        amount = int(input())
        return amount

    except ValueError:
        print("Oops...invalid value try again")
        proceed()
        return set_amount()
        