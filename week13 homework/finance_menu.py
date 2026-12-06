from utilities import alert

def stock_menu_ui():
    alert("Profile Settings")
    texts = [
        "1. Search Stocks",
        "2. S&P500 Stockpicker",
        "3. Back to Main Menu"
        ]
    for text in texts:
        print(text+"\n")
    alert("Please select the function you require:")