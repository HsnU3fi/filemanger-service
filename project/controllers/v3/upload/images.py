"""

"""
import os
from flask import request, make_response, jsonify, send_from_directory, current_app, g, abort
from flask_restful import Resource

from project.helpers.auth import login_required
from project.logics.upload.save_image import save_file


class UploadImages(Resource):
    @staticmethod
    def get(**kwargs):
        _path = os.path.join(*[kwargs[key] for key in sorted(kwargs.keys())])
        return send_from_directory(current_app.config["UPLOAD_PATH"], _path)

    @staticmethod
    @login_required()
    def post():
        """.. http:post:: /v3/upload/images

            upload a file image

            **Example request**:

            .. sourcecode:: http

                POST /v3/upload/images HTTP/1.1
                Host: example.com
                Content-Type: application/json
                Cache-Control: no-cache

                POST /v3/upload/images HTTP/1.1
                Host: example.com
                Authorization: bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJuYW1laWQiOiI5IiwidW5pcXVlX25hbWUi
                OiJ1bmtub3duKDkpIiwic3ViIjoidW5rbm93big5KSIsImlzcyI6Imh0dHA6Ly9sb2NhbGhvc3QvIiwiYXVkIjoiYjlkYzc
                xMmM5NTJiNGFhZmI0ODFhYmVkZTBmZWM0ZDgiLCJleHAiOjE5MDgwMDMxODgsIm5iZiI6MTQ5NzE3ODI0NX0.oNLGOLxMi_
                1JSXB8rlrmi5DF4QCEhfO0C0CqJbxmkBY
                Cache-Control: no-cache
                Content-Type: multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW

                ------WebKitFormBoundary7MA4YWxkTrZu0gW
                Content-Disposition: form-data; name="image"; filename=""
                Content-Type: 


                ------WebKitFormBoundary7MA4YWxkTrZu0gW--
            **Example response**:

            .. sourcecode:: http

                HTTP/1.0 400
                {
                    "errors": ["اطلاعات ارسالی معتبر نمی\u200cباشد"
                                ],
                    "message": "اطلاعات ارسالی معتبر نمی\u200cباشد"
                
                }
            
            **Example response**:
            .. sourcecode:: http
                HTTP/1.0 400
                
                "/home/rezaoptic/projects/file_manager/file_manager/media/2017/08/02"
                
            :statuscode 204: image file successfully uploaded
            :statuscode 400: argument error
            """
        file_relative_path = None
        image = request.files.get("image")
        if image:
            file_relative_path = save_file(image, current_app.config["UPLOAD_PATH"])
        temp = request.files.get('temp')
        if temp:
            file_relative_path = save_file(image, current_app.config["UPLOAD_PATH"])

        if not file_relative_path:
            return {'message': 'You should post a file'}, 400
        return make_response(jsonify(file_relative_path), 201)


class UploadDocs(Resource):
    @staticmethod
    @login_required()
    def get(**kwargs):
        role = g.roles
        if "zeus" in role or "marketer" in role:
            _path = os.path.join(*[kwargs[key] for key in sorted(kwargs.keys())])
            return send_from_directory(current_app.config["UPLOAD_PATH"], _path)
        else:
            abort(403, "")

    @staticmethod
    @login_required()
    def post():
        """.. http:post:: /v3/upload/docs

            upload a file image

            **Example request**:

            .. sourcecode:: http

                POST /v3/upload/docs HTTP/1.1
                Host: example.com
                Content-Type: application/json
                Cache-Control: no-cache

                POST /v3/upload/docs HTTP/1.1
                Host: example.com
                Authorization: bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJuYW1laWQiOiI5IiwidW5pcXVlX25hbWUi
                OiJ1bmtub3duKDkpIiwic3ViIjoidW5rbm93big5KSIsImlzcyI6Imh0dHA6Ly9sb2NhbGhvc3QvIiwiYXVkIjoiYjlkYzc
                xMmM5NTJiNGFhZmI0ODFhYmVkZTBmZWM0ZDgiLCJleHAiOjE5MDgwMDMxODgsIm5iZiI6MTQ5NzE3ODI0NX0.oNLGOLxMi_
                1JSXB8rlrmi5DF4QCEhfO0C0CqJbxmkBY
                Cache-Control: no-cache
                Content-Type: multipart/form-data; boundary=----WebKitFormBoundary7MA4YWxkTrZu0gW

                ------WebKitFormBoundary7MA4YWxkTrZu0gW
                Content-Disposition: form-data; name="image"; filename=""
                Content-Type:


                ------WebKitFormBoundary7MA4YWxkTrZu0gW--
            **Example response**:

            .. sourcecode:: http

                HTTP/1.0 400
                {
                    "errors": ["اطلاعات ارسالی معتبر نمی\u200cباشد"
                                ],
                    "message": "اطلاعات ارسالی معتبر نمی\u200cباشد"

                }

            **Example response**:
            .. sourcecode:: http
                HTTP/1.0 400

                "/home/rezaoptic/projects/file_manager/file_manager/media/2017/08/02"

            :statuscode 204: image file successfully uploaded
            :statuscode 400: argument error
            """
        role = g.roles
        if "zeus" in role or "marketer" in role:
            image = request.files["image"]
            file_relative_path = save_file(image, current_app.config["UPLOAD_PATH"], True, "docs")
            return make_response(jsonify(file_relative_path), 200)
        else:
            abort(403, "")

