"""Auth decorators used for authenticate requests
"""
import json

import jwt
from base64 import urlsafe_b64decode
from flask import request, abort, g, current_app
from functools import wraps

from werkzeug.exceptions import HTTPException

from .applications import get_application_auth_keys


def login_required(**options):
    """
    :param roles: acceptable roles
    :type roles: list of str
    :param permissions: acceptable permissions
    :type permissions: int
    """
    acceptable_roles = options.get('roles')
    acceptable_permissions = options.get('permissions')

    def _login_required(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if request.method == 'OPTIONS':
                return f(*args, **kwargs)
            try:
                token = request.headers['Authorization'][7:]
                jwt_data = token.split('.')[1]
                jwt_data = urlsafe_b64decode(jwt_data + '=' * (len(jwt_data) % 4))
                jwt_data_json = json.loads(jwt_data.decode('utf-8'))
                app_id = jwt_data_json['app']
                client_id, client_secret = get_application_auth_keys(app_id)
                jwt_result = jwt.decode(token,
                                        urlsafe_b64decode(client_secret),
                                        algorithms=['HS256'], audience=client_id,
                                        options={'verify_nbf': False, 'verify_iat': False})
                g.sso_id = jwt_result.get('nameid')
                g.user_id = jwt_result['id']
                g.app_id = jwt_result['app']
                g.merchant_roles = jwt_result.get('merchant_roles', {})
                g.roles = jwt_result.get("role", [])
                g.service = jwt_result.get('svc', {}).get(current_app.config['SERVICE_NAME'], {})
                g.permissions = g.service.get('perm', 0)

                if not g.service and 'rostam' not in g.roles:
                    print(g.user_id + ': service is disabled')
                    return abort(403)

                if acceptable_roles:
                    has_access = False
                    for acceptable_role in acceptable_roles:
                        if acceptable_role in g.roles:
                            has_access = True
                            break
                    if not has_access:
                        return abort(403)
                if acceptable_permissions and acceptable_permissions & g.permissions == 0:
                    print(g.user_id + ': service permission denied')
                    return abort(403)
            except HTTPException as ex:
                raise ex
            except:  # any kind of error(signature exp, invalid header, invalid payload and etc.)
                return abort(401)
            return f(*args, **kwargs)
        return wrapper
    return _login_required
