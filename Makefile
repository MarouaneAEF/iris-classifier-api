.PHONY: docker-steps network build-api run-api stop-api build-nginx run-nginx stop-nginx start-project
docker-steps: network build-api run-api build-nginx run-nginx
build-api:
	@echo ">> [API] Construction de l'image Docker iris-api"
	docker image build -t iris-api -f src/api/Dockerfile .
run-api:
	@echo ">> [API] Lancement du conteneur iris-container"
	docker container run --rm -d --network iris-network --name iris-container iris-api
stop-api:
	@echo ">> [API] Arrêt du conteneur iris-container"
	docker container stop iris-container
build-nginx:
	@echo ">> [NGINX] Construction de l'image Docker iris-nginx"
	docker image build -t iris-nginx -f deployments/nginx/Dockerfile .
run-nginx:
	@echo ">> [NGINX] Lancement du conteneur nginx-container"
	docker container run --rm -d --network iris-network -p 80:80 --name nginx-container iris-nginx
stop-nginx:
	@echo ">> [NGINX] Arrêt du conteneur nginx-container"
	docker container stop nginx-container
network:
	@echo ">> [NETWORK] Création du réseau Docker iris-network"
	docker network create iris-network || true
start-project:
	@echo "Initialisation du projet..."
	$(MAKE) docker-steps
	@echo "Projet initialisé avec succès. L'API est accessible via NGINX sur le port 80."
