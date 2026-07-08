APP_PORT=51445

.PHONY: build run docker-up docker-down

build:
	mvn package -DskipTests -q

run:
	java -jar target/*.jar --server.port=$(APP_PORT)

docker-up:
	docker compose up --build

docker-down:
	docker compose down
