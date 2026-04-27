FROM python:3.11-slim

COPY . .

RUN pip instal -r reqirements.txt

CMD [ "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "80" ]
