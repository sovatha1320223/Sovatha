FROM python:3.12-slim

WORKDIR /

COPY fastapi / fastapi/

RUN pip install fastapi[standard]

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]