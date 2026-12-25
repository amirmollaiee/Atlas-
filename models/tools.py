from dataclasses import dataclass
from enum import Enum



class Status(Enum):
    AVAILABLE="available"
    MAINTENANCE="maintenance"
    SCRAPPED="scrapped"

@dataclass
class Tool:
    status:Status
    name:str
    category:str
    brand_model:str
    quantity:int
    id:int | None = None
    description:str|None = None




