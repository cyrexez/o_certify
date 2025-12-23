# O_Certify - Certificate Generator

A Flask-based web application to generate certificates from CSV data.

## Features

- Load names from CSV file
- Display certificate list
- Generate individual certificates
- Print/Download certificates as PDF

## Local Development

### Using uv (recommended)

```bash
# Install dependencies
uv sync

# Run the app
uv run python main.py
```

Visit http://localhost:5001

### Using Docker

```bash
# Build the image
docker build -t o_certify .

# Run the container
docker run -p 5001:5001 o_certify
```

Visit http://localhost:5001

## Project Structure

```
o_certify/
├── main.py              # Flask application
├── names.csv            # Input data
├── templates/           # HTML templates
│   ├── certificate.html
│   └── single_certificate.html
├── Dockerfile
└── pyproject.toml
```

## CSV Format

```csv
ID,First Name,Last Name,Email,Phone
1,John,Doe,john.doe@email.com,+1-555-0101
```
