import os
import shutil
from glob import glob
from itertools import chain

from PIL import Image

files = (chain.from_iterable(glob(os.path.join(x[0], '*.*')) for x in os.walk('/data/images')))


def resize_image(_path):
    try:
        img = Image.open(_path)
    except:
        return

    max_with, max_height = 1080, 1080
    resize_ratio = min(min(max_with, img.width) / img.width,
                       min(max_height, img.height) / img.height)

    if resize_ratio < 1:
        try:
            # save original image without size
            new_width = int(img.width * resize_ratio)
            new_height = int(img.height * resize_ratio)
            img = img.resize((new_width, new_height), Image.ANTIALIAS)
            _path2 = _path + '2.jpg'
            img.save(_path2, optimize=True)
            if file_size(_path2) > 0:
                os.remove(_path)
                shutil.move(_path2, _path)
                print('image resize: %s' % _path)
            else:
                print('could not resize image %s' % _path2)
                os.remove(_path2)
        except Exception as ex:
            try:
                print(str(ex))
            except:
                print('err on resize image')


def file_size(fname):
    import os
    statinfo = os.stat(fname)
    return statinfo.st_size


for file in files:
    resize_image(file)
