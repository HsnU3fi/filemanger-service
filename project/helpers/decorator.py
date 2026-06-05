"""

"""
import jwt
from base64 import urlsafe_b64decode
from flask import current_app, request, abort, g
from functools import wraps


def jwt_auth():
    def auth2(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            try:
                token = request.headers['Authorization'][7:]
                jwt_result = jwt.decode(token,
                                        urlsafe_b64decode(current_app.config["CLIENT_SECRET"]),
                                        algorithms=['HS256'], audience=current_app.config["CLIENT_ID"],
                                        options={'verify_nbf': False, 'verify_iat': False})
                g.user_id = jwt_result['nameid']
                g.role = jwt_result.get("role", [])
            except Exception:
                abort(401)
            else:
                return f(*args, **kwargs)
        return wrapper
    return auth2
