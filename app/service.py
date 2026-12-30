from models.tools import Tool,Status,Category
from data.repository import insert_tool

def add_tool(tool:Tool):
    insert_tool(tool)

def get_tools():
    pass




