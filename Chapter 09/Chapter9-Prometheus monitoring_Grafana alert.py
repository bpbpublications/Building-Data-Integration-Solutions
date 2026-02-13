*************** Grafana alert on Prometheus monitoring*****************

from prometheus_client import Counter, start_http_server
import time

# Define a Prometheus counter for job failures
job_failure_count = Counter(
    'job_failure_count',
    'Number of ETL job failures in patient-record-sync pipeline'
)

def simulate_etl_job():
    """
    Simulate ETL job execution.
    Randomly fail to increment job_failure_count.
    """
    import random
    if random.choice([True, False, False]):  # ~33% chance of failure
        print("ETL job failed!")
        job_failure_count.inc()
    else:
        print("ETL job succeeded.")

def check_alert():
    """
    Check if job_failure_count > 0 for 5 minutes.
    """
    failure_start = None
    while True:
        current_failures = job_failure_count._value.get()
        if current_failures > 0:
            if failure_start is None:
                failure_start = time.time()
            elif time.time() - failure_start >= 300:  # 5 minutes
                print("ALERT: ETL job failure detected in patient-record-sync pipeline")
                print("Severity: critical")
                print("Description: Failure count exceeded threshold. Investigate immediately.")
                break
        else:
            failure_start = None
        time.sleep(10)

if __name__ == "__main__":
    # Start Prometheus metrics server
    start_http_server(8000)
    print("Prometheus metrics available at http://localhost:8000/metrics")

    # Run ETL simulation and alert check in parallel
    import threading
    threading.Thread(target=check_alert, daemon=True).start()

    while True:
        simulate_etl_job()
        time.sleep(30)
