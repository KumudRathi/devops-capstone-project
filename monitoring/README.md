
# TaskFlow Monitoring

Monitoring is implemented using Prometheus and Grafana.

## Tools
- Prometheus
- Grafana
- Helm
- Kubernetes

## Installation
helm repo add prometheus-community https://prometheus-community.github.io/helm-charts

helm upgrade --install monitoring prometheus-community/kube-prometheus-stack --namespace monitoring --create-namespace

## Verification
kubectl get pods -n monitoring
kubectl get svc -n monitoring

## Grafana
http://localhost:3000

## Prometheus
http://localhost:9090
