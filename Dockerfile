FROM python:3.12-slim
WORKDIR /app
COPY relayops ./relayops
ENV PORT=8000 RELAYOPS_DB=/tmp/relayops.db
EXPOSE 8000
CMD ["python3", "-m", "relayops.server"]
