FROM python:3.12-slim
COPY index.html szl-space-hologram.css szl-space-hologram.js /app/
WORKDIR /app
EXPOSE 7860
CMD ["python", "-m", "http.server", "7860", "--bind", "0.0.0.0"]
