from fastapi import FastAPI, status, Body, HTTPException, Request, Form, Path
from fastapi.responses import HTMLResponse
from typing import List
from pydantic import BaseModel
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory='templates')

users = []


class User(BaseModel):
    id: int
    username: str
    age: int


@app.get('/')
def start_page(request: Request) -> HTMLResponse:
    return templates.TemplateResponse('users.html', {'request': request, 'users_list': users})


@app.get('/user/{user_id}')
def get_users(request: Request, user_id: int) -> HTMLResponse:
    found_user = None
    for index, user in enumerate(users):
        if user.id == user_id:
            found_user = users[index]
            return templates.TemplateResponse('users.html', {'request': request, 'user': found_user})
    if found_user is None:
        raise HTTPException(status_code=404, detail='User was not found')



@app.post('/user/{username}/{age}')
def create_user(username: str = Path(min_length=5, max_length=20, description='Enter username', example='UrbanUser'),
                age: int = Path(ge=18, le=120, description='Enter age', example='24')) -> User:
    user_id = 1 if not users else users[-1].id + 1
    new_user = User(id=user_id, username=username, age=age)
    users.append(new_user)
    return new_user


@app.put('/user/{user_id}/{username}/{age}')
def update_user(user_id: int,
                username: str = Path(min_length=5, max_length=20, description='Enter username', example='UrbanUser'),
                age: int = Path(ge=18, le=120, description='Enter age', example='24')
                ) -> User:
    found_user = False
    for user in users:
        if user.id == user_id:
            user.username = username
            user.age = age
            found_user = True
            return user
    if not found_user:
        raise HTTPException(status_code=404, detail='User was not found')



@app.delete('/user/{user_id}')
def delete_user(user_id: int) -> User:
    found_user = None
    for index, user in enumerate(users):
        if user.id == user_id:
            found_user = users.pop(index)
            return found_user
    if found_user is None:
        raise HTTPException(status_code=404, detail='User was not found')

