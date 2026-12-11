from app.services.auth import hash_password, verify_password


def test_password_is_hashed():
    password = "SecurePass123"

    hashed = hash_password(password)

    assert hashed != password
    assert verify_password(password, hashed) is True


def test_wrong_password_is_rejected():
    password = "SecurePass123"
    wrong_password = "WrongPass123"

    hashed = hash_password(password)

    assert verify_password(wrong_password, hashed) is False
def test_access_token_creation_and_decoding():
    from app.services.auth import create_access_token, decode_access_token

    token = create_access_token({"sub": "1"})
    payload = decode_access_token(token)

    assert payload["sub"] == "1"