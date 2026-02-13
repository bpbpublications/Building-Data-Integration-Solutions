kafka-topics.sh --create \
--bootstrap-server kafka-broker:9092 \
--replication-factor 3 \
--partitions 6 \
--topic telemetry-sensor-events
