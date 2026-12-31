from .database import get_connection
from models.tools import Tool

def insert_tool(tool:Tool):
    connection=get_connection()
    connection.execute(
        """
        INSERT INTO tools(name,brand_model,quantity,status,category,description)
        VALUES(?,?,?,?,?,?)
""",(tool.name,tool.brand_model,tool.quantity,tool.status.value,tool.category.value,tool.description)
    )
    connection.commit()
    connection.close()


def select_tool():
    connection=get_connection()
    cursor=connection.execute(
        """SELECT id,name,brand_model,quantity,status,category,description FROM tools
"""
    )
    data=cursor.fetchall()
    connection.close()
    return data