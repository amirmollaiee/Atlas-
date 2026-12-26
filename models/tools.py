from dataclasses import dataclass
from enum import Enum



class Status(Enum):

    AVAILABLE="available"
    MAINTENANCE="maintenance"
    SCRAPPED="scrapped"

class Category(Enum):

    SPLICING="splicing"
    TESTING= "testing"
    CABLING= "cabling"


@dataclass
class Tool:
    status:Status 
    category:Category
    name:str
    brand_model:str
    quantity:int
    id:int | None = None
    description:str|None = None




