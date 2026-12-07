FROM python:3.13-slim
WORKDIR /app
COPY jobfeed ./jobfeed
COPY data ./data
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
CMD ["python", "-m", "jobfeed.api"]
