import os

from io import BytesIO

import shutil

from config import TestConfig
from tests.static.static_info import test_image_dir, token, test_fake_image_dir, token_with_roles
from tests.unit_test import FlaskTestCase


class TestUpload(FlaskTestCase):
    def test_upload_image__return_200(self):
        try:
            os.mkdir(TestConfig.UPLOAD_PATH)
        except:
            pass
        with open(test_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        header = {"Authorization": token}
        rv = self.app.post("v3/upload/images", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 201

    def test_upload_image__return_err_400(self):
        header = {"Authorization": token}
        with open(test_fake_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        rv = self.app.post("v3/upload/images", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 400

    def test_upload_image__build_directory_for_uploading(self):
        try:
            os.mkdir(TestConfig.UPLOAD_PATH)
        except:
            pass
        if os.path.exists(TestConfig.UPLOAD_PATH):
            shutil.rmtree(TestConfig.UPLOAD_PATH)
        with open(test_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        header = {"Authorization": token}
        rv = self.app.post("v3/upload/images", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 201

    def test_upload_image__return_400_image_file_extension(self):
        try:
            os.mkdir(TestConfig.UPLOAD_PATH)
        except:
            pass
        with open(test_fake_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        header = {"Authorization": token}
        rv = self.app.post("v3/upload/images", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 400

    def test_upload_image__return_401_auth(self):
        rv = self.app.post("v3/upload/images", content_type="multipart/form-data")
        assert rv.status_code == 401

    def test_upload_image_docs__return_200(self):
        try:
            os.mkdir(TestConfig.UPLOAD_PATH)
        except:
            pass
        with open(test_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        header = {"Authorization": token_with_roles}
        rv = self.app.post("v3/upload/docs", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 200

    def test_upload_image_docs__return_403(self):
        try:
            os.mkdir(TestConfig.UPLOAD_PATH)
        except:
            pass
        with open(test_image_dir, "rb") as img1:
            image_string = BytesIO(img1.read())
        header = {"Authorization": token}
        rv = self.app.post("v3/upload/docs", content_type="multipart/form-data",
                           data={"image": (image_string, "test_img.png")}, headers=header)
        assert rv.status_code == 403
