FROM python:alpine

RUN apk update && apk add bash

WORKDIR /app
ENV PYTHONPATH="${PYTHONPATH}:/app"

COPY ai-agent/requirements.txt .
RUN pip3 install -r requirements.txt

COPY ai-agent .

# You wanna live forever?
CMD ["tail", "-f", "/dev/null"]