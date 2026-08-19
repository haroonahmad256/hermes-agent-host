FROM python:3.10
WORKDIR /code
RUN pip install --no-cache-dir hermes-agent fastapi uvicorn
COPY . .
EXPOSE 10000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "10000"]
