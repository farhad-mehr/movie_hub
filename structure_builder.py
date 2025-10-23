import os

# مسیر پایه پروژه
base_path = "root"

# ساختار پیشنهادی پروژه FastAPI
structure = {
    "app": {
        "__init__.py": "",
        "main.py": """from fastapi import FastAPI\n\napp = FastAPI(title='My FastAPI Project')\n""",
        "api": {
            "__init__.py": "",
            "v1": {
                "__init__.py": "",
                "users.py": "from fastapi import APIRouter\n\nrouter = APIRouter()\n",
                "items.py": "from fastapi import APIRouter\n\nrouter = APIRouter()\n",
            },
            "v2": {"__init__.py": ""},
        },
        "core": {
            "__init__.py": "",
            "config.py": "# Configuration settings",
            "security.py": "# Security utilities (JWT, OAuth2)",
        },
        "models": {
            "__init__.py": "",
        },
        "schemas": {
            "__init__.py": "",
        },
        "crud": {
            "__init__.py": "",
        },
        "services": {
            "__init__.py": "",
        },
        "db": {
            "__init__.py": "",
            "base.py": "# Base declarative for SQLAlchemy",
            "session.py": "# SessionLocal and engine",
        },
        "utils": {"__init__.py": "", "hashing.py": "# Password hashing functions"},
        "tests": {"__init__.py": "", "test_users.py": "# Test cases for users"},
    },
    "alembic": {},
    "requirements.txt": "fastapi\nuvicorn\nsqlalchemy\npydantic\npython-dotenv\n",
    ".env": "# Environment variables",
}


def create_structure(base, struct):
    for name, content in struct.items():
        path = os.path.join(base, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            with open(path, "w") as f:
                f.write(content)


create_structure(base_path, structure)
print(f"Project structure created at {base_path}/")
