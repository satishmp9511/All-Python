from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

@app.get("/")
def home():
    return {"message":"wellcome to Movie Ticket Booking"}

class Movie(BaseModel):
    user_name: str
    age: int
    movie_id: int
    coupon_code: str
    p_type:str

movie_list=[]
with open(r"m.txt","r") as f:
    for i in f:
        cl=i.strip()
        mo,key,t_p,cop=cl.split(":")
        movie_list.append([mo,key,t_p,cop])

@app.post("/book_ticket")
def book_ticket(movie: Movie):
    if movie.age >= 18:
        for i in range(0,len(movie_list)):
            if movie.movie_id == int(movie_list[i][1]):
                for i in range(0,len(movie_list)):
                    if movie.coupon_code == movie_list[i][3]:
                        dis=int(movie_list[i][2])
                        dis_=(dis*20)/100
                        dis_dis=dis-dis_
                        if movie.p_type in ["A","B"]:
                            dis_dis-=150
                        return {
                            "message": f"Ticket booked successfully for {movie.user_name} for movie ID {movie.movie_id} Movie name {movie_list[i][0]} and Total is {dis_dis}."}
                else:
                    l=movie_list[i][2]
                    if movie.p_type in ["A","B"]:
                        l-=150  
                    return {
                        "message": f"Ticket booked successfully for {movie.user_name} for movie ID {movie.movie_id} Movie name {movie_list[i][0]} and Total is {l}."}
        else:
            return {"message": "Invalid movie ID. Please check the available movies."}
    else:
        return {"message": "You must be at least 18 years old to book a ticket."}



