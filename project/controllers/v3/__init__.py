from flask import Blueprint
from flask_restful import Api

from project.controllers.v3.hello import Hello
from project.controllers.v3.upload.images import UploadImages, UploadDocs
from project.controllers.v3.upload.files import UploadFiles

api_bp = Blueprint("file_manager", __name__, url_prefix="/v3")
api = Api(api_bp)

api.add_resource(UploadImages, "/upload/images",
                 "/<a1>/<a2>/<a3>/<a4>/<a5>", endpoint="upload_image")

api.add_resource(UploadFiles, "/upload/files",
                 "/files/<a1>/<a2>/<a3>/<a4>/<a5>")

api.add_resource(UploadDocs, "/upload/docs", "/docs/<a1>/<a2>/<a3>/<a4>/<a5>", endpoint="upload_docs")

api.add_resource(Hello, "/hello")
