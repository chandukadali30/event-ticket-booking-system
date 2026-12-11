from app.services.auth import create_access_token, decode_access_token


def test_access_token_contains_user_id():
    token = create_access_token({"sub": "1"})

    payload = decode_access_token(token)

    assert payload["sub"] == "1"
def test_invalid_token_is_rejected():
    from fastapi.testclient import TestClient
    from fastapi import FastAPI, Depends, HTTPException
    from app.services.dependencies import get_current_user

    app = FastAPI()

    @app.get("/protected")
    def protected(user=Depends(get_current_user)):
        return {"user_id": user.id}

    client = TestClient(app)
    response = client.get(
        "/protected",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401