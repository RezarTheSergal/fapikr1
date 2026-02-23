from fastapi import FastAPI
from fastapi.responses import HTMLResponse, FileResponse
from models import User, UserWithAge, Feedback, ValidatedFeedback, CalculationRequest

app = FastAPI()

# Хранилище для отзывов
feedbacks = []

# Task 1.1 - GET / returns JSON welcome message
@app.get("/")
async def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# Task 1.3 - POST /calculate - calculator (sum of two numbers)
@app.post("/calculate")
async def calculate(data: CalculationRequest):
    result = data.num1 + data.num2
    return {"result": result}

# Task 1.4 - GET /users - return user information
@app.get("/users")
async def get_users():
    user = User(name="Ваше Имя и Фамилия", id=1)
    return user

# Task 1.5 - POST /user - check user age and return with is_adult flag
@app.post("/user")
async def check_user_age(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# Task 2.1 and 2.2 - POST /feedback - submit feedback with validation
@app.post("/feedback")
async def submit_feedback(feedback: ValidatedFeedback):
    feedbacks.append(feedback.model_dump())
    return {"message": f"Feedback received. Thank you, {feedback.name}."}

# Task 1.2 - GET /html - return HTML file
@app.get("/html", response_class=HTMLResponse)
async def get_html():
    return FileResponse('index.html')