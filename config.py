import os


class DefaultConfig(object):
    SERVICE_NAME = os.getenv("SERVICE_NAME", "file")
    UPLOAD_PATH = os.getenv("UPLOAD_PATH", os.path.join((os.path.dirname(__file__)), "media/"))
    # DOCS_UPLOAD_PATH = os.getenv("UPLOAD_PATH", os.path.join((os.path.dirname(__file__)), "docs_files/"))
    ALLOWED_FILE_EXTENSIONS = ["jpg"]
    API_VERSIONS = ["v3"]
    CLIENT_ID = os.getenv("CLIENT_ID", "b9dc712c952b4aafb481abede0fec4d8")
    CLIENT_SECRET = os.getenv("CLIENT_SECRET", "J0RYjUcIZHgm41GyPt4wEWUqKzOPXCQAY7n2_ZkQ7WE==")
    INTERNAL_REQUEST_AUTHENTICATION_TOKEN = os.getenv("INTERNAL_REQUEST_AUTHENTICATION_TOKEN",
                                                      "bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9.eyJuYW1laWQiOiJmaWxlbWFuYWdlci1zZXJ2aWNlIiwiaWQiOiI1OTgxYTFlNDFkNDFjODRjYWU5MDRmZDIiLCJ1bmlxdWVfbmFtZSI6ImZpbGVtYW5hZ2VyLXNlcnZpY2UiLCJzdWIiOiJmaWxlbWFuYWdlci1zZXJ2aWNlIiwiaXNzIjoiaHR0cDovL2xvY2FsaG9zdC8iLCJhdWQiOiJiOWRjNzEyYzk1MmI0YWFmYjQ4MWFiZWRlMGZlYzRkOCIsImV4cCI6OTk5OTk5OTk5OSwibmJmIjoxNDk3MTc4MjQ1LCJyb2xlIjpbInpldXMiLCJyb3N0YW0iXSwiYXBwIjoiNWE5NTYzZjM4NDllMDY3NzEwNWRmNTI5In0.bYxMXr0WNSdr1WqLjFrxvS3yyOounfm3WS87Li7a0Ns")
    CURRENT_SERVER = "https://api.raad.cloud/files/v3/files"

    img_max_size_split = os.getenv("IMAGE_MAX_SIZE", "1080,1080").split(',')
    IMAGE_MAX_SIZE = (int(img_max_size_split[0]), int(img_max_size_split[1]))

    APPLICATION_URL = os.getenv("APPLICATION_URL", "https://api.raad.cloud/application/v3")


class DevConfig(DefaultConfig):
    DEBUG = True


class ProductionConfig(DefaultConfig):
    DEBUG = False


class TestConfig(DefaultConfig):
    TESTING = True
    UPLOAD_PATH = os.path.join((os.path.dirname(__file__)), "Test_media/")
