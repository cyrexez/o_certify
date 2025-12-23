FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copy dependency files
COPY pyproject.toml .
COPY uv.lock .

# Install dependencies
RUN uv sync --frozen

# Copy application files
COPY . .

# Expose port
EXPOSE 5001

# Run the application
CMD ["uv", "run", "python", "main.py"]