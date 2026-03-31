#!/bin/bash
docker build -t demo-app:latest app/
kind load docker-image demo-app:latest --name=monitoring-demo
kubectl apply -f k8s/