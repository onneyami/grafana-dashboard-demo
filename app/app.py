from flask import Flask, request
from prometheus_client import Counter, Histogram, generate_latest, REGISTRY
import time
import random

app = Flask(__name__)

REQUEST_COUNT = Counter('http_requests_total', 'Total HTTP requests', ['method', 'endpoint', 'status'])
REQUEST_LATENCY = Histogram('http_request_duration_seconds', 'HTTP request latency', ['method', 'endpoint'])
ERROR_COUNT = Counter('http_errors_total', 'Total HTTP errors', ['method', 'endpoint'])

@app.route('/')
def hello():
    start = time.time()
    method = request.method
    endpoint = '/'
    
    if random.random() < 0.1:
        REQUEST_COUNT.labels(method=method, endpoint=endpoint, status='500').inc()
        ERROR_COUNT.labels(method=method, endpoint=endpoint).inc()
        return "Internal Server Error", 500
    
    time.sleep(random.uniform(0, 0.5))
    
    latency = time.time() - start
    REQUEST_LATENCY.labels(method=method, endpoint=endpoint).observe(latency)
    REQUEST_COUNT.labels(method=method, endpoint=endpoint, status='200').inc()
    
    return "Hello, World!"

@app.route('/metrics')
def metrics():
    return generate_latest(REGISTRY), 200, {'Content-Type': 'text/plain'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)