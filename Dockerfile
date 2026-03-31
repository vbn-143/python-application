From python:3.9-slim
LABEL this is a docker file for the python application
MAINTAINER Bhavana Gone
WORKDIR /app
Copy . .
RUN pip install -r requirements.txt
EXPOSE 5000
CMD ["python", "app.py"]