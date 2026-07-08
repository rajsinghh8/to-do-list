@echo off
set SERVER_PORT=51445
mvn package -DskipTests -q
for %%f in (target\*.jar) do set JAR_FILE=%%f
java -jar %JAR_FILE% --server.port=%SERVER_PORT%
