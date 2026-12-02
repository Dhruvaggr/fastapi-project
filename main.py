from fastapi import FastAPI
app = FastAPI()

# Home route
@app.get("/")   
def home():
    return {"message":"Welcome to fastapi"}

#about route

@app.get("/about")
def about():
    return {"message":"This is about route"}

#users
@app.get("/users")
def users():
    return {"users":["Dhruv","Ramesg"]}


#dynamic routing with type validation (int, str)
@app.get("/users/{user_id}")
def get_users(user_id:str):  
    return {"user_id":user_id}



#query parameters
#/users?name=Dhruv
#None --> Optional Parameter
# =0 is defualt parameter
@app.get("/query_check")
def query_check(name:str = None, age:int = 0):
    return {
           "message":{
            "name":name,
            "age":age
        }
    }