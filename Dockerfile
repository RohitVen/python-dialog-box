# Use an official Python runtime as a parent image
from python:3.13-slim

# Install python tkinter
RUN apt-get install -y python3-tk

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Run dialog.py when the container launches
CMD ["python", "dialog.py"]