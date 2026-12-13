#imports
import webbrowser
import pyautogui



url_source = "./urls.txt" #the file path that contains the urls to be cycled through

chrome_path = 'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe %s' #This is the path to google chrome. If the user wants to use a different browser, this path needs to be edited.

test_url = "https:www.google.com"

test_list = ["www.google.com", "www.youtube.com"]

'''
Opens a window with the requested url
'''
def open_window(url) -> None:
    webbrowser.open(url=url, new = 2)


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
    pass

    #read urls.txt and convert it into a list of urls to open

    url_list = get_urls(url_source)
    #url_list = test_list

    #itterate through the list, opening all strings into a new window
    
    for i in url_list:
        open_window(i)
        input()



    #open_window(test_url)
    
    




if __name__ == "__main__":
    __main__()