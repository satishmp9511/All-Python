class loan(BaseModel):
    ammount:int
    id_number:int
    income:float
    work_yeare:int
loan_list_number=[]
with open("p.txt","r") as f:
    for i in f:
        cl=i.strip()
        key=cl.split(",")
        loan_list_number.append(key)
print(loan_list_number)
@app.post("/loan")
def loan(loan:loan):
    for i in range(len(loan_list_number)):
        if loan.id_number == int(loan_list_number[i][0])and loan.ammount<loan.income*5 and loan.work_yeare>2:
            return {"message":"you are eligible for loan"}
    else:
        return {"message":"you are not eligible for loan"}
