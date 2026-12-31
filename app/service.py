from models.tools import Tool,Status,Category
from data.repository import insert_tool,select_tool

def add_tool(tool:Tool):
    insert_tool(tool)

def get_tools():
    data=select_tool()
    return data




