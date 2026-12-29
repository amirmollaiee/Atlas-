import os
import platform
from .service  import add_tool,get_tools
from models.tools import Tool, Status ,Category
from .completer import completer_setup
def clear_page():
    if platform.system() == "Windows":
        os.system("cls")
    else:
        os.system("clear")
def add_tools_cli():
    clear_page()
    print("please enter tools info:")
    name=input("enter name of tools >> ").strip()
    brand=input("enter brand of tools >> ").strip()
    description=input("enter description of tools >> ").strip().lower()
    status=input("stauts:available|maintenance|scrapped>").strip().lower()
    category=input("category:splicing|testing|cabling>").strip().lower()
    try:
        quantity=int(input("enter quantity of tools(number) >> "))
        instance=Tool(name=name,brand_model=brand,quantity=quantity,description=description,status=Status(status),category=Category(category))
    except(ValueError):
        clear_page()
        print("please enter valid value")
        return 
    add_tool(tool=instance)

def cli_stream():
    completer_setup()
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
            add_tools_cli()

        elif result == "show_list":
            data=get_tools()
            for i in data:
                print(i)
            
        elif result == "search_tool":
            print("SearchTool")

        else:
            print("unrecognized input.(help|h)")
    
    clear_page()
    print("GoodBye:)")
