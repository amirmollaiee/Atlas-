from dataclasses import dataclass

@dataclass
class Tool:

    name:str
    category:str
    brand_model:str
    quantity:int
    status:str
    id:int=None
    description:str=None


