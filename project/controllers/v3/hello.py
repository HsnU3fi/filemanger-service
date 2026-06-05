"""

"""
import os
from flask import request, make_response, jsonify, send_from_directory, current_app
from flask_restful import Resource

from project.helpers.auth import login_required
from project.logics.upload.file import save_file


class Hello(Resource):
    @staticmethod
    def get():
        return make_response(jsonify("hello world XD"), 200)
