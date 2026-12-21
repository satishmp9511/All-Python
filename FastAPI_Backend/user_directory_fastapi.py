from fastapi import FastAPI

app=FastAPI()

id={
    101:{"name":"satish","age":19},
    102:{"name":"sai","age":20},
    103:{"name":"siva","age":20},
    104:{"name":"sathish","age":22},
    105:{"name":"sathish","age":20},
}

@app.get("/cm/{cmid}")

def det_id(cmid:int):
    if cmid not in id:
        return {"message":"id not found"}
    profile=id[cmid]
    return {"message":f"your name is {profile['name']} and your age is {profile['age']}"}

@app.get("/age")
def get_id(age:int):
    # f=[
    #     c for c in id
    #     if id["age"]==age
    # ]
    return{
        "message":f"wellcome ",
        "age":age
    }
