import uuid
import os
from datetime import datetime
from marshmallow.exceptions import ValidationError


def gen_path(file_name, extra=None, existing_guid=None):
    """
    generate path and new name for image file
    :param existing_guid:
    :param file_name:
    :type file_name: str
    :param extra: extra information to append to file name
    :type extra: str
    :return: path for save image and new image file name
    :rtype: tuple
    """
    y, m, d = datetime.utcnow().strftime("%Y-%m-%d").split("-")
    try:
        extension = file_name.rsplit('.', 1)[1].lower()
    except IndexError:
        raise ValidationError('فایل ارسالی دارای فرمت نمی باشد')
    guid = existing_guid or uuid.uuid4().hex
    base_name = guid + y + m + d
    if extra:
        base_name += extra
    file_name = base_name + "." + extension
    _dir = os.path.join(y, m, d)
    return _dir, file_name, guid


def get_relative_path(file_name):
    _file_name = file_name
    if '.' in file_name:
        _file_name = _file_name.split('.')[0]
    if '_' in file_name:
        _file_name = _file_name.split('_')[0]
    y = _file_name[-8: -4]
    m = _file_name[-4: -2]
    d = _file_name[-2:]
    _path = os.path.join('', y, m, d, file_name)
    return _path
