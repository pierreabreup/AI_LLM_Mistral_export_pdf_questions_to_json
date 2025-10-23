FROM python:3.11
RUN curl -sSL https://install.python-poetry.org | python3 -

WORKDIR /workspace

COPY poetry.lock .
COPY pyproject.toml .

