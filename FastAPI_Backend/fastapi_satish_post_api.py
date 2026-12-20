class hi(BaseModel):
    name:str
    age:int

@app.post("/satish")
def satish(appp:hi):
    return {"name":"satish","age":19,"message":appp}
