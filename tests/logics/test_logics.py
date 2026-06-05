from marshmallow import ValidationError

from tests.unit_test import FlaskTestCase
from project.logics.upload.save_image import gen_path


class TestLogics(FlaskTestCase):
    def test_gen_path(self):
        with self._app.app_context():
            rv = gen_path("Test.jpg")
            assert len(rv) == 3

    def test_gen_path__raise_validation_err(self):
        with self._app.app_context():
            with self.assertRaises(ValidationError):
                gen_path("Test")
