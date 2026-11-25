# docker/local/Dockerfile
FROM python:3.13

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libsasl2-dev \
    libldap2-dev \
    python3-dev \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --upgrade pip \
    -i https://mirrors.aliyun.com/pypi/simple/ \
    --extra-index-url https://mirror.yandex.ru/mirrors/pypi/simple/ \
    --extra-index-url https://pypi.org/simple/

COPY docker/local/requirements.txt /app/

RUN pip install --no-cache-dir --retries 5 \
    -r requirements.txt \
    -i https://mirrors.aliyun.com/pypi/simple/ \
    --extra-index-url https://mirror.yandex.ru/mirrors/pypi/simple/ \
    --extra-index-url https://pypi.org/simple/

COPY . /app/
COPY docker/local/web_entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

EXPOSE 8000

ENTRYPOINT ["/entrypoint.sh"]
