FROM python:3.12-alpine

# Install chromium + driver + dependency
RUN apk add --no-cache \
    chromium \
    chromium-chromedriver \
    nss \
    freetype \
    harfbuzz \
    ttf-freefont \
    ca-certificates \
    bash

# Install selenium
RUN pip install --no-cache-dir selenium

# Set environment
ENV CHROME_BIN=/usr/bin/chromium-browser
ENV CHROMEDRIVER=/usr/bin/chromedriver

# Workdir
WORKDIR /app

# Copy script
COPY run.py .

# Run
CMD ["python", "run.py"]
