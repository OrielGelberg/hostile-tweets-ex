docker build -t your-dockerhub-username/hostile-tweets-ex .

docker run -d --name hostile-app -p 8000:8000 your-dockerhub-username/hostile-tweets-ex

docker push your-dockerhub-username/hostile-tweets-ex