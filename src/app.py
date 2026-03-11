"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from pathlib import Path
import json
import os
import secrets

from fastapi import Cookie, FastAPI, HTTPException, Response
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(
    title="Mergington High School API",
    description="API for viewing and signing up for extracurricular activities",
)

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount(
    "/static",
    StaticFiles(directory=os.path.join(Path(__file__).parent, "static")),
    name="static",
)

# In-memory activity database
activities = {
    "Chess Club": {
        "description": "Learn strategies and compete in chess tournaments",
        "schedule": "Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 12,
        "participants": ["michael@mergington.edu", "daniel@mergington.edu"],
    },
    "Programming Class": {
        "description": "Learn programming fundamentals and build software projects",
        "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
        "max_participants": 20,
        "participants": ["emma@mergington.edu", "sophia@mergington.edu"],
    },
    "Gym Class": {
        "description": "Physical education and sports activities",
        "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
        "max_participants": 30,
        "participants": ["john@mergington.edu", "olivia@mergington.edu"],
    },
    "Soccer Team": {
        "description": "Join the school soccer team and compete in matches",
        "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
        "max_participants": 22,
        "participants": ["liam@mergington.edu", "noah@mergington.edu"],
    },
    "Basketball Team": {
        "description": "Practice and play basketball with the school team",
        "schedule": "Wednesdays and Fridays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["ava@mergington.edu", "mia@mergington.edu"],
    },
    "Art Club": {
        "description": "Explore your creativity through painting and drawing",
        "schedule": "Thursdays, 3:30 PM - 5:00 PM",
        "max_participants": 15,
        "participants": ["amelia@mergington.edu", "harper@mergington.edu"],
    },
    "Drama Club": {
        "description": "Act, direct, and produce plays and performances",
        "schedule": "Mondays and Wednesdays, 4:00 PM - 5:30 PM",
        "max_participants": 20,
        "participants": ["ella@mergington.edu", "scarlett@mergington.edu"],
    },
    "Math Club": {
        "description": "Solve challenging problems and participate in math competitions",
        "schedule": "Tuesdays, 3:30 PM - 4:30 PM",
        "max_participants": 10,
        "participants": ["james@mergington.edu", "benjamin@mergington.edu"],
    },
    "Debate Team": {
        "description": "Develop public speaking and argumentation skills",
        "schedule": "Fridays, 4:00 PM - 5:30 PM",
        "max_participants": 12,
        "participants": ["charlotte@mergington.edu", "henry@mergington.edu"],
    },
}

SESSION_COOKIE_NAME = "teacher_session"
SESSION_DURATION_SECONDS = 60 * 60 * 8
active_sessions: dict[str, str] = {}


class LoginRequest(BaseModel):
    username: str
    password: str


def load_teacher_credentials() -> dict[str, str]:
    credentials_path = current_dir / "teachers.json"
    with credentials_path.open("r", encoding="utf-8") as file:
        raw_data = json.load(file)

    credentials = {}
    for teacher in raw_data:
        username = teacher.get("username")
        password = teacher.get("password")
        if username and password:
            credentials[username] = password
    return credentials


teacher_credentials = load_teacher_credentials()


def get_authenticated_teacher(session_token: str | None) -> str | None:
    if not session_token:
        return None
    return active_sessions.get(session_token)


def require_teacher_auth(session_token: str | None) -> str:
    username = get_authenticated_teacher(session_token)
    if not username:
        raise HTTPException(status_code=401, detail="Teacher login required")
    return username


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/auth/login")
def login(request: LoginRequest, response: Response):
    expected_password = teacher_credentials.get(request.username)
    if expected_password is None or expected_password != request.password:
        raise HTTPException(status_code=401, detail="Invalid username or password")

    session_token = secrets.token_urlsafe(32)
    active_sessions[session_token] = request.username

    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value=session_token,
        httponly=True,
        max_age=SESSION_DURATION_SECONDS,
        samesite="lax",
    )

    return {"message": "Teacher logged in", "username": request.username}


@app.post("/auth/logout")
def logout(
    response: Response,
    teacher_session: str | None = Cookie(default=None, alias=SESSION_COOKIE_NAME),
):
    if teacher_session:
        active_sessions.pop(teacher_session, None)

    response.delete_cookie(key=SESSION_COOKIE_NAME)
    return {"message": "Teacher logged out"}


@app.get("/auth/me")
def auth_me(
    teacher_session: str | None = Cookie(default=None, alias=SESSION_COOKIE_NAME),
):
    username = get_authenticated_teacher(teacher_session)
    return {"authenticated": username is not None, "username": username}


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(
    activity_name: str,
    email: str,
    teacher_session: str | None = Cookie(default=None, alias=SESSION_COOKIE_NAME),
):
    """Sign up a student for an activity"""
    require_teacher_auth(teacher_session)

    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Student is already signed up")

    # Add student
    activity["participants"].append(email)
    return {"message": f"Signed up {email} for {activity_name}"}


@app.delete("/activities/{activity_name}/unregister")
def unregister_from_activity(
    activity_name: str,
    email: str,
    teacher_session: str | None = Cookie(default=None, alias=SESSION_COOKIE_NAME),
):
    """Unregister a student from an activity"""
    require_teacher_auth(teacher_session)

    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Activity not found")

    # Get the specific activity
    activity = activities[activity_name]

    # Validate student is signed up
    if email not in activity["participants"]:
        raise HTTPException(
            status_code=400,
            detail="Student is not signed up for this activity",
        )

    # Remove student
    activity["participants"].remove(email)
    return {"message": f"Unregistered {email} from {activity_name}"}
