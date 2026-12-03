.PHONY: docker-steps build-api run-api stop-api
docker-steps: build-api run-api
build-api:
	docker image build -t iris-api -f src/api/Dockerfile .
run-api:
	docker container run --rm -d -p 8000:8000 --name iris-api-container iris-api
stop-api:
	docker container stop iris-api-container
	