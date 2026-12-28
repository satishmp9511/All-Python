from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Current folder setup
templates = Jinja2Templates(directory=".")

# 1. Home Route
@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request, 
        name="1.html", 
        context={"ans": None, "n1": None, "n2": None}
    )

# 2. Calculate Route
@app.post("/calculate", response_class=HTMLResponse)
def calculate(request: Request, num1: int = Form(...), num2: int = Form(...)):
    total = num1 + num2
    # 'ans' name se total pass kar rahe hain
    return templates.TemplateResponse(
        request=request, 
        name="1.html", 
        context={"ans": total, "n1":num1, "n2": num2}
    )
