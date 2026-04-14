FROM python:3.12-slim  # Use the official lightweight Python 3.12 image as the base

WORKDIR /app  # Set the working directory inside the container to /app

COPY requirements.txt ./  # Copy the requirements file into the container
RUN pip install --no-cache-dir -r requirements.txt  # Install Python dependencies from requirements.txt

COPY app.py ./  # Copy the Streamlit application code into the container

EXPOSE 8501  # Inform Docker that the container listens on port 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]  # Start the Streamlit app when the container runs
