# auth.py - password and login token
import hashlib
import secrets
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer

from database import run

# reads the token sent with each request
bearer = HTTPBearer()


def scramble(password, salt):
    # turns the password into a code that cannot be reversed
    code = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 600000)
    return code.hex()


def hash_password(password):
    # salt = random text, so same passwords get different codes
    salt = secrets.token_hex(16)
    # we save salt and code together, never the real password
    return salt + ":" + scramble(password, salt)


def check_password(password, saved):
    salt, code = saved.split(":")
    return scramble(password, salt) == code


def create_token(user_id):
    # random text that proves the user has logged in
    token = secrets.token_hex(32)
    run("UPDATE users SET token = ? WHERE id = ?", [token, user_id])
    return token


def current_user(login=Depends(bearer)):
    # find the user who owns this token
    users = run("SELECT * FROM users WHERE token = ?", [login.credentials])
    if not users:
        raise HTTPException(401, "Invalid token")
    return users[0]
