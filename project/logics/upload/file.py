"""

"""
import os
from project.logics.upload import gen_path


def save_file(file, upload_path, dir_name="temp"):
    """save file on disk
    :param dir_name:
    :param file: file to save
    :type file: file
    :param upload_path: upload path
    :type upload_path: str
    :return: path of file
    :rtype: str
    """
    _dir, file_name, _ = gen_path(file.filename)
    _dir = os.path.join(dir_name, _dir)
    abs_dir = os.path.join(upload_path, _dir)
    os.makedirs(abs_dir, exist_ok=True)
    _original_file_path = os.path.join(abs_dir, file_name)
    file_relative_path = os.path.join(_dir, file_name)
    file.save(_original_file_path)
    return file_relative_path
