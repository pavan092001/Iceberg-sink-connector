FROM confluentinc/cp-kafka-connect:7.6.1

ARG ICEBERG_VERSION=1.11.0
ARG ICEBERG_CONNECT_DIR=/usr/share/java/kafka-connect-iceberg

USER root

# 1. Avro converter + Schema Registry client (lets Connect deserialize the
#    Avro records your persistence service produces, using the schema registry)
RUN confluent-hub install --no-prompt confluentinc/kafka-connect-avro-converter:7.6.1

# 2. Iceberg Kafka Connect sink runtime (shaded jar with all Iceberg deps bundled)
RUN mkdir -p ${ICEBERG_CONNECT_DIR} && \
    curl -sSL -o ${ICEBERG_CONNECT_DIR}/iceberg-kafka-connect-runtime.jar \
      "https://repo1.maven.org/maven2/org/apache/iceberg/iceberg-kafka-connect-runtime/${ICEBERG_VERSION}/iceberg-kafka-connect-runtime-${ICEBERG_VERSION}.jar"

# 3. AWS SDK v2 bundle so S3FileIO can talk to MinIO (S3-compatible endpoint)
RUN curl -sSL -o ${ICEBERG_CONNECT_DIR}/bundle-aws.jar \
      "https://repo1.maven.org/maven2/software/amazon/awssdk/bundle/2.29.26/bundle-2.29.26.jar"

USER appuser
