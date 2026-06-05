# FileManager Project
FROM alpine:3.6

MAINTAINER Salar Moghaddam "salarmgh@gmail.com"

# Install System requirnment pakcages
RUN addgroup -g 1000 www-data && adduser -u 1000 -HD -G www-data www-data && apk add --update --no-cache gcc python3 python3-dev musl-dev ca-certificates \
        uwsgi uwsgi-python3 py3-pip linux-headers make jpeg-dev zlib-dev

# Copy requirenments
COPY ["entrypoint.sh", "requirements.txt", "/"]

# Install python packages
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy project files
COPY [".", "/var/www"]

RUN apk del --purge musl-dev python3-dev gcc && \
        chmod +x /entrypoint.sh && chown -R www-data. /var/www

WORKDIR "/var/www"

ENTRYPOINT ["/entrypoint.sh"]

