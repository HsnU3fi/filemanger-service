"""manage applications such as cache applications from app-service
or reload them if needed
"""
from datetime import datetime

import requests
from flask import current_app

applications = {}

APPLICATION_CACHE_TIME_SECONDS = 60 * 60


def get_application_info(application_id):
    """get application info and its services
    :param application_id: id of application
    :return: application information
    """
    if application_id in applications:
        application = applications[application_id]
        if (datetime.utcnow() - application['loaded_at']).seconds < APPLICATION_CACHE_TIME_SECONDS:
            return application
    headers = {"Authorization": current_app.config["INTERNAL_REQUEST_AUTHENTICATION_TOKEN"],
               "api-key": "5aa7e856ae7fbc00016ac5a03a113ad6a4e34cf7babfbf8be795d9fa"}
    response = requests.get(current_app.config["APPLICATION_URL"] +
                            "/applications/" + application_id + "?services=true",
                            headers=headers)
    if not response.ok:
        return None
    application = response.json()
    application['loaded_at'] = datetime.utcnow()
    applications[application_id] = application
    return application


def get_application_auth_keys(application_id):
    """Gets client id and secret key for given id
    :param application_id: id of application existing in app-service
    :return: client_id, client_secret
    """
    application = get_application_info(application_id)
    return application['client_id'], application['client_secret']


def get_application_permissions(application_id):
    """Gets application permissions from app-service
    :param application_id: id of application to get permissions
    :return: is_enabled, services
    :rtype: bool, dict
    """
    application = get_application_info(application_id)
    return application.get('is_enabled', False), application.get('services')
