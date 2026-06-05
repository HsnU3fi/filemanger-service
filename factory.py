import pprint

from flask import Flask, jsonify, request
# from flask_cors import CORS
from flask_cors import CORS

from config import DefaultConfig
# from project.extensions import db
from marshmallow.exceptions import ValidationError as MarshmallowValidationError

# from project.helpers.exceptions import NotFoundError, ForbiddenError

default_app_name = "file_manager_service"


def create_app(config=None, app_name=default_app_name):
    app = Flask(app_name)
    configure_app(app, config)
    configure_blueprints(app)
    configure_extensions(app)
    configure_custom_errors(app)
    # configure_before_request(app)
    return app


def configure_app(app, config):
    if config is not None:
        app.config.from_object(config)
    else:
        app.config.from_object(DefaultConfig)


def configure_blueprints(app):
    api_versions = app.config["API_VERSIONS"]
    for api_version in api_versions:
        blueprints = __import__("project.controllers.{}".format(api_version), fromlist=[api_version])
        app.register_blueprint(blueprints.api_bp)


def configure_extensions(app):
    CORS(app, resources={r"/*": {"origins": "*",
                                 "expose_headers": ["X-ACCESS-TOKEN",
                                                    "X-EXPIRES-IN",
                                                    "X-TOKEN-TYPE"]
                                 }
                         },
         supports_credentials=True)


def configure_custom_errors(app):
    # @app.errorhandler(NotFoundError)
    # def validation_error(error):
    #     _error = dict(message='اطلاعات مورد نظر یافت نشد')
    #     if error.field and error.error:
    #         _error['errors'] = {
    #             error.field: [error.error]
    #         }
    #     elif error.error:
    #         _error['message'] = error.error
    #     return jsonify(_error), 404
    #
    # @app.errorhandler(ForbiddenError)
    # def validation_error(error):
    #     _error = dict(message='شما به این قسمت دسترسی ندارید')
    #     if error.field and error.error:
    #         _error['errors'] = {
    #             error.field: [error.error]
    #         }
    #     elif error.error:
    #         _error['message'] = error.error
    #     return jsonify(_error), 403

    @app.errorhandler(MarshmallowValidationError)
    def marshmallow_validation_error(error):
        _error = dict(message='اطلاعات ارسالی معتبر نمی‌باشد')
        _error['errors'] = error.messages
        return jsonify(_error), 400


def configure_before_request(app):
    @app.before_request
    def print_requests():
        print(pprint.pformat(request.environ, depth=5))
        print("REQUEST BODY:")
        print(request.get_data().decode("utf-8"))
