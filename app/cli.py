import os
import platform

def clear_page():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")

def cli_stream():
    print("welcome to Atlas")
    while True:

        try :
            result=input("#>> ").lower().strip()
        except (KeyboardInterrupt,EOFError):
            break

        if result in ("h","help"):
            print("""
        help| h       show this page
        clear         clear work space
        exit          close the app
        add_tool      adding tools to list
        show_list     show all tools 
        search_tool   find  tools in list
""")
        elif result == "clear":
            clear_page()

        elif result == "exit":
            break

        elif result == "add_tool":
            print("AddTool")

        elif result == "show_list":
            print("ShowList")

        elif result == "search_tool":
            print("SearchTool")
        else:
            print("unrecognized input.(help|h)")
    
    clear_page()
    print("GoodBye:)")