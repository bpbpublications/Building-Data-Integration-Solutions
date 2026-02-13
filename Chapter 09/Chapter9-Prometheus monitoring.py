*************** Prometheus python exporter for monitoring******************

from prometheus_client import start_http_server, Summary
import random
import time

# Define a metric to track job duration
job_duration = Summary('pipeline_job_duration_seconds', 'Time spent processing a job')

@job_duration.time()
def process_job():
    # Simulate job duration
    time.sleep(random.uniform(0.5, 2.0))

if __name__ == '__main__':
    # Start up the server to expose metrics
    start_http_server(8000)  # Prometheus will scrape metrics from http://localhost:8000/metrics
    print("Prometheus metrics server started on port 8000")

    # Generate jobs indefinitely
    while True:
        process_job()
