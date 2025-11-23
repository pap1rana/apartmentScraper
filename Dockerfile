FROM mcr.microsoft.com/playwright/python:v1.46.0-jammy

# --- System deps for Playwright Chromium ---
RUN apt-get update && apt-get install -y \
    libnss3 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libxfixes3 \
    wget \
    && apt-get clean

# --- Install Playwright + Chromium ---
RUN pip install --no-cache-dir playwright
RUN playwright install chromium

# --- Set working directory ---
WORKDIR /app

# --- Copy project files ---
COPY . .

# --- Install Python dependencies ---
RUN pip install --no-cache-dir -r requirements.txt

# --- Start worker loop (main() every 30 min) ---
CMD ["python", "worker.py"]
