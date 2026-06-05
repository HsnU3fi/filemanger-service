"""

"""
import os
from flask import current_app
from PIL import Image, ExifTags
from marshmallow.exceptions import ValidationError

from . import gen_path


def save_file(file, upload_path, save_original_file=False, dir_name="images"):
    """
    saving file on disk
    :param dir_name:
    :param file: image file
    :type file: file
    :param upload_path: upload path
    :type upload_path: str
    :param save_original_file: resize image or not
    :type save_original_file: bool
    :return: path of image
    :rtype: str
    """
    # if file.filename != "" and allowed_image_file(file.filename):
    try:
        img = Image.open(file)

    except:
        raise ValidationError('فایل ارسالی از نوع عکس نمی‌باشد')

    for orientation in ExifTags.TAGS.keys():
        if ExifTags.TAGS[orientation] == 'Orientation':
            break

    file_name = file.filename

    if '.jpeg' in file_name or ".jpg" in file_name:
        image_exif = img._getexif()
        if image_exif:
            image_exif_items = image_exif.items()
            exif = dict(image_exif_items)
            if exif[orientation] == 6:
                img = img.rotate(270)

    _dir, file_name, img_guid = gen_path(file.filename)
    _dir = os.path.join(dir_name, _dir)
    abs_dir = os.path.join(upload_path, _dir)
    os.makedirs(abs_dir, exist_ok=True)
    # save original image without size
    _original_image_path = os.path.join(abs_dir, file_name)
    file_relative_path = os.path.join(_dir, file_name)
    img.save(_original_image_path, optimize=True)
    if not save_original_file:
        max_with, max_height = current_app.config["IMAGE_MAX_SIZE"]
        resize_ratio = min(min(max_with, img.width) / img.width,
                           min(max_height, img.height) / img.height)
        if resize_ratio < 1:
            new_width = int(img.width * resize_ratio)
            new_height = int(img.height * resize_ratio)
            img = img.resize((new_width, new_height), Image.ANTIALIAS)

        extra = '_%sx%s' % (img.width, img.height)
        _, file_name, _ = gen_path(file.filename, extra, img_guid)
        file_relative_path = os.path.join(_dir, file_name)
        _image_path = os.path.join(abs_dir, file_name)
        img.save(_image_path, optimize=True)
        return file_relative_path
    return file_relative_path
    # else:
    #     raise ValidationError('اطلاعات ارسالی معتبر نمی‌باشد')

