from fastapi import FastAPI, Depends, HTTPException, Header
from models import UserRegister, UserLogin, Asset
from auth import hash_password, verify_password, create_jwt, verify_jwt, save_user, get_user, r
from blockchain import call_register_asset
import json

app = FastAPI(title="Asset Registry w/ Redis")

def auth_user(Authorization: str = Header(None)):
    if not Authorization or not Authorization.startswith("Bearer "):
        raise HTTPException(401, "Missing token")

    token = Authorization.split()[1]
    username = verify_jwt(token)
    if not username:
        raise HTTPException(403, "Invalid token")

    return username

@app.post("/register")
def register_user(user: UserRegister):
    if get_user(user.username):
        raise HTTPException(400, "User exists")

    hashed = hash_password(user.password)
    save_user(user.username, hashed)
    return {"message": "User registered"}

@app.post("/login")
def login(user: UserLogin):
    stored = get_user(user.username)
    if not stored or not verify_password(user.password, stored["password"]):
        raise HTTPException(401, "Invalid login")

    token = create_jwt(user.username)
    return {"token": token}

@app.post("/assets")
def register_asset(asset: Asset, username: str = Depends(auth_user)):
    key = f"asset:{asset.id}"
    if r.exists(key):
        raise HTTPException(400, "Asset exists")

    r.set(key, json.dumps(asset.model_dump()))

    call_register_asset(username, asset.id, str(asset.metadata))
    return {"status": "registered", "asset": asset}

@app.get("/assets/{asset_id}")
def get_asset(asset_id: str, username: str = Depends(auth_user)):
    data = r.get(f"asset:{asset_id}")
    if not data:
        raise HTTPException(404, "Asset not found")
    return json.loads(data)
