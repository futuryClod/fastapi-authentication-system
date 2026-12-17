from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field
from database import Base, engine
import models
from fastapi import Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db
from auth import hash_password, verify_password, create_access_token
from fastapi import HTTPException
from fastapi import Response
from fastapi.responses import RedirectResponse
from auth import verify_access_token


app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name = "static")
Base.metadata.create_all(bind=engine)

class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(min_length=7, max_length=128)

class UserLogin(BaseModel):
    email: str
    password: str

def get_current_user(request: Request, db : Session):
    token = request.cookies.get("access_token")

    if not token:
        return None

    payload = verify_access_token(token)

    if payload is None:
        return None

    try:
        user_id = int(payload["sub"])
    except (KeyError, ValueError, TypeError):
        return None

    existing_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    return existing_user


@app.get("/")
def home(request : Request, db: Session = Depends(get_db)):

    user = get_current_user(request, db)

    if user is not None:
        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )
    else:
        return RedirectResponse(url="/login", status_code=303)
    
    return {"message": "Welcome to my website"}

@app.get("/login")
def login(request: Request, db: Session = Depends(get_db)):

    user = get_current_user(request, db)

    if user is not None:
        return RedirectResponse(url="/dashboard", status_code=303)

    
    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )

@app.get("/register")
def registration_page(request: Request, db: Session = Depends(get_db)):

    user = get_current_user(request, db)

    if user is not None:
        return RedirectResponse(
            url="/dashboard",
            status_code=303
        )

    
    return templates.TemplateResponse(
        request=request,
        name="register.html"
    )

@app.get("/dashboard")
def dashboard(request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)

    if user is None:
        return RedirectResponse(url="/login", status_code=303)
    
    return templates.TemplateResponse(
        request=request,
        name="dashboard.html",
        context={"user": user}
    )

@app.post("/register", status_code=201)
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()
    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )
    hashed_password = hash_password(user.password)
    new_user = models.User(
        username = user.username,
        email = user.email,
        password_hash = hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {
        "message": "Registration successful",
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email
    }

@app.post("/login")
def login_page(user: UserLogin, response: Response, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()
    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    verified_password = verify_password(user.password, existing_user.password_hash)
    if not verified_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token({"sub" : str(existing_user.id)})
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age = 1800
    )

    return{
        "message": "Login successful"
    }

@app.post("/logout")
def logout(response: Response):
    response.delete_cookie(key="access_token")
    return{
        "message": "Logout Successful"
    }