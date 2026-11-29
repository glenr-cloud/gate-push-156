FROM python:3.12-alpine
WORKDIR /app
COPY marker.txt /app/marker.txt
# Each push changes marker.txt, so this step is never cached: a build lasts at least 100 s.
RUN sleep 100
COPY server.py /app/server.py
USER 10001
EXPOSE 8080
CMD ["python", "/app/server.py"]
