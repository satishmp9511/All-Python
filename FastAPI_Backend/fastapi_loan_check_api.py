from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class form(BaseModel):
    name:str
    age:int
    ammount:float
    year:int

@app.post("/ceak")
def ceak_bl(appc:form):
    k=appc.age-20
    a=(
        appc.ammount>1000 and
        appc.ammount<1000000 and 
        appc.year>=3 and 
        appc.year<=k
    )
    return {
        "name":appc.name,
        "your age":appc.age,
        "your loan":"aporyd"if a else "sorry"
    }
