#imports
import webbrowser
import pyautogui
import tkinter
from tkinter import ttk



url_source = "./urls.txt" #the file path that contains the urls to be cycled through

chrome_path = 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe %s' #This is the path to google chrome. If the user wants to use a different browser, this path needs to be edited.

test_url = "https:www.google.com"

test_list = ["www.google.com", "www.youtube.com"]

global url_list
global root


'''
Opens a window with the requested url
'''
def open_window() -> None:
    global url_list
    global root
    if len(url_list) > 0:
        webbrowser.open(url=url_list.pop(0), new = 2)
    else:
        root.quit()



'''
Convert the newline seperated list found in url_source into a list of strings
'''
def get_urls(url_source) -> list:
    with open(url_source) as file:
        lines = [line.rstrip() for line in file]

    return lines


'''
When opened, a window opens. This window has a button which, when pressed, opens a chrome tap
'''
def __main__():
    global url_list
    global root

    #read urls.txt and convert it into a list of urls to open
    
    url_list = get_urls(url_source)
    #url_list = test_list

    #create GUI element
    root = tkinter.Tk()

    root.geometry("150x100")

    frm = ttk.Frame(root, padding=10)

    frm.grid()

    new_window_button = ttk.Button(frm, text="Open next webpage", command=open_window).grid(column=0, row=0)
    


    

    

    #itterate through the list, opening all strings into a new window
    root.mainloop()
        



    #open_window(test_url)
    
    




if __name__ == "__main__":
    __main__()