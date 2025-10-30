FROM python:3.11-slim


# Install build tools (if needed) and cleanup
RUN apt-get update \
&& apt-get install -y --no-install-recommends build-essential \
&& rm -rf /var/lib/apt/lists/*


# Create working directory
WORKDIR /app/pipeline/


# Copy project files
COPY . /app/pipeline/


# Install required Python packages
RUN pip install --no-cache-dir pandas numpy matplotlib seaborn scikit-learn scipy requests


# Default to interactive bash as requested
CMD ["/bin/bash"]