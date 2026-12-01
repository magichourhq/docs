FROM python@sha256:4840d514c583a4d3d8cad3940e68dee6f0f6f3635c12fcd0a3d74c21a5b93a54

RUN python -m pip install --no-cache-dir --only-binary=:all: ray==2.60.0 Pillow==13.0.0
COPY --chmod=0644 preview_sizes.py /usr/local/bin/magic-hour-ray-previews.py
ENTRYPOINT ["python", "/usr/local/bin/magic-hour-ray-previews.py"]
