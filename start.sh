#!/usr/bin/env bash
set -e
SERVER_PORT=51445
mvn package -DskipTests -q
JAR_FILE=$(ls target/*.jar | head -n 1)
java -jar "$JAR_FILE" --server.port=$SERVER_PORT
