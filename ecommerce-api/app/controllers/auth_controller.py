from app.services import auth_service
def register(data): return auth_service.register_user(data.email, data.password)
def login(data): return auth_service.login_user(data.email, data.password)