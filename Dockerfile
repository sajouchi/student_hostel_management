# Base language
FROM python:3.9

# Working Directory
WORKDIR /app

# Copying the essentials
COPY . /app

# Installing dependencies
RUN pip install -r requirements.txt

# Expose Port
EXPOSE 8501

# Command for executing the docker image file to to use container
CMD ["streamlit","run","app.py"]