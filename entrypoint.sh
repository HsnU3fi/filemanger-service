#!/bin/sh
if [ $1 == "uwsgi" ]; then
#       if [ _IS_DEV != "" ]; then
#       fi
        shift
        chown www-data. -R /data
        /usr/sbin/uwsgi --uid www-data --gid www-data --chdir=/var/www --socket=0.0.0.0:9000 \
                --plugin python3 --wsgi-file run.py $@
elif [ $1 == "sh" ]; then
        sh
fi
