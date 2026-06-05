import unittest
from datetime import datetime
from config import TestConfig
from factory import create_app
from project.helpers.auth.applications import applications


class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        app = create_app(TestConfig)
        self.app = app.test_client()
        self._app = app
        applications['fake_id'] = applications['5a9563f3849e0677105df529'] = {
            "_id": "5a9563f3849e0677105df529",
            "name": "new app",
            "client_id": "b9dc712c952b4aafb481abede0fec4d8",
            "client_secret": "J0RYjUcIZHgm41GyPt4wEWUqKzOPXCQAY7n2_ZkQ7WE==",
            "filemanager": {
                "product": {
                    "bitwise_abilities": 0,
                    "is_enabled": True,
                    "modified_at": "2018-03-05T12:17:05.299Z"
                }
            },
            "is_enabled": True,
            "loaded_at": datetime.utcnow()
        }

        # db.create_all()

    def tearDown(self):
        pass


if __name__ == "__main__":
    unittest.main()
