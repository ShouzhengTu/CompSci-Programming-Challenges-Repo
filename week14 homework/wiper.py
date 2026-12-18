from concurrent.futures.thread import ThreadPoolExecutor
import requests
import subprocess
import random as r
import tkinter as tk


#Replicator unique function
def contents():
    content = """
  ██▒   █▓    ██▓    ██▀███      █    ██      ██████           
  ▓██░   █▒   ▓██▒   ▓██ ▒ ██▒    ██  ▓██▒   ▒██    ▒           
  ▓██  █▒░   ▒██▒   ▓██ ░▄█ ▒   ▓██  ▒██░   ░ ▓██▄             
    ▒██ █░░   ░██░   ▒██▀▀█▄     ▓▓█  ░██░     ▒   ██▒          
    ▒▀█░     ░██░   ░██▓ ▒██▒   ▒▒█████▓    ▒██████▒▒          
    ░ ▐░     ░▓     ░ ▒▓ ░▒▓░   ░▒▓▒ ▒ ▒    ▒ ▒▓▒ ▒ ░          
    ░ ░░      ▒ ░     ░▒ ░ ▒░   ░░▒░ ░ ░    ░ ░▒  ░ ░          
      ░░      ▒ ░     ░░   ░     ░░░ ░ ░    ░  ░  ░            
        ░      ░        ░           ░              ░            
      ░                                                        
  ▓█████     ███▄ ▄███▓    ██▓███      ██▓    ██▀███     ▓█████ 
  ▓█   ▀    ▓██▒▀█▀ ██▒   ▓██░  ██▒   ▓██▒   ▓██ ▒ ██▒   ▓█   ▀ 
  ▒███      ▓██    ▓██░   ▓██░ ██▓▒   ▒██▒   ▓██ ░▄█ ▒   ▒███   
  ▒▓█  ▄    ▒██    ▒██    ▒██▄█▓▒ ▒   ░██░   ▒██▀▀█▄     ▒▓█  ▄ 
  ░▒████▒   ▒██▒   ░██▒   ▒██▒ ░  ░   ░██░   ░██▓ ▒██▒   ░▒████▒
  ░░ ▒░ ░   ░ ▒░   ░  ░   ▒▓▒░ ░  ░   ░▓     ░ ▒▓ ░▒▓░   ░░ ▒░ ░
  ░ ░  ░   ░  ░      ░   ░▒ ░         ▒ ░     ░▒ ░ ▒░    ░ ░  ░
    ░      ░      ░      ░░           ▒ ░     ░░   ░       ░   
    ░  ░          ░                   ░        ░           ░  ░
                                                                                                                            
  """
    return content


def replicator(quantity, size=1):
    counter = 0
    for i in range(quantity):
        for j in range(counter, counter+(2**i)):
            create_file(f"virus{j}.txt",contents() * (1 * size),"w")
            subprocess.run(["open", f"virus{j}.txt"])
            counter += 1

def set_file_size():
    return int(input("SIZE:"))

def replicator_launcher():
    size = set_file_size()
    q = quantity()
    replicator(q, size)

#Cat unique class and functions

def get_https_cats():
    http_cats = (
        100, 101, 102, 103, 200, 201, 202, 203, 204, 205, 206, 207, 208, 214, 226, 300, 301, 302, 303, 304, 305, 307,
        308,
        400, 401, 402, 403, 404, 405, 406, 407, 408, 409, 411, 412, 413, 414, 415, 416, 417, 418, 420, 421, 422,
        423,
        424, 425, 426, 428, 429, 431, 444, 450, 451, 497, 498, 499, 500, 501, 502, 503, 504, 506, 507, 508, 509, 510,
        511,
        521, 522, 523, 525, 530, 599)
    return http_cats


def download(i):
    url = f'https://http.cat/{r.choice(get_https_cats())}'
    response, name = api_access(url, i)
    image = response.content
    create_file(name, image, "wb")
    return name


def download_and_open_cat_driver(quantity=10):
    handles = []
    for i in range(0,2**quantity,16):
        indexes = range(i,min(i+16,quantity))
        with ThreadPoolExecutor(max_workers=16) as executor:
            handles =list(executor.map(download, indexes))
        launch_cat_surprise(handles)


def launch_cat_surprise(handles):
    screen = get_window_size()
    for i in handles:
        x, y = window_x_y(*screen)
        script = window_pos(x, y, i)
        subprocess.run(["open", i])
        subprocess.run(["osascript", "-e", script])


def window_pos(x, y,name):
    script = f'tell application "Preview" to set bounds of window "{name}" to {{{x},{y},{x + 500},{y + 500}}}'
    return script


def get_window_size():
    root = tk.Tk()
    height = root.winfo_screenheight()
    width = root.winfo_screenwidth()
    root.destroy()
    return height,width


def api_access(url, i):
    response = requests.get(url)
    filename = f"cats{i}.jpg"
    return response, filename


def run_cat():
    q = quantity()
    download_and_open_cat_driver(q)


#Share Functions
def create_file(filename, content, mode):
    with open(filename, mode) as f:
        f.write(content)


def window_x_y(width, height):
    x = r.randint(0, width)
    y = r.randint(0, height)
    return x, y


def em_shutdown(app):
    if input("Please Enter Shut Down Code:") == "1":
        subprocess.run(["killall", app])


def quantity():
    return int(input("Input 'n' of 2^n:"))

#main utilites

def alert(text):
    print(len(text) * "-")
    print(text)
    print(len(text) * "-")


def creat_menu():
    alert("Welcome to The Virus Empire")
    ui = [
        "Please Select the Virus You Want to initiate:",
        "1. Replicator(highly dangerous may cause permanent damage to device)",
        "2. Cat Jump Scare(Political)"
        "3. exit"
    ]
    for i in ui:
        print(i)
    alert("please select(1/2):")


def choices(choice):
    if choice == "1":
        replicator_launcher()
    elif choice == "2":
        run_cat()
    else:
        exit()


def selection():
    return input().strip()


def main():
    while True:
        creat_menu()
        choice = selection()
        choices(choice)

main()


