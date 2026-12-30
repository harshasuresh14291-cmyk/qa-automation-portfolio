def login(username, password):
    if not username or not password:
        return "Username and password are required"

    if username == "qa_user" and password == "Test@123":
        return "Login successful"

    return "Invalid username or password"
