
import os
from flask import Flask, jsonify, request, render_template
import requests

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static",
    static_url_path="/static"
)

# Microservices URLs
USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://127.0.0.1:5001")
PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://127.0.0.1:5002")
ORDER_SERVICE_URL = os.getenv("ORDER_SERVICE_URL", "http://127.0.0.1:5003")

# Kubernetes API configuration
KUBERNETES_API = "https://kubernetes.default.svc"
SERVICE_ACCOUNT_PATH = "/var/run/secrets/kubernetes.io/serviceaccount"

def get_kubernetes_data(endpoint):
    token_path = os.path.join(SERVICE_ACCOUNT_PATH, "token")
    ca_path = os.path.join(SERVICE_ACCOUNT_PATH, "ca.crt")

    with open(token_path, "r") as token_file:
        token = token_file.read().strip()

    response = requests.get(
        f"{KUBERNETES_API}/api/v1/{endpoint}"
        if endpoint in ["pods", "nodes"]
        else f"{KUBERNETES_API}/apis/apps/v1/{endpoint}",
        headers={"Authorization": f"Bearer {token}"},
        verify=ca_path,
        timeout=5
    )

    response.raise_for_status()
    return response.json()


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "service": "api-gateway",
        "status": "healthy"
    })


# Kubernetes Monitoring
@app.route("/k8s/monitoring", methods=["GET"])
def kubernetes_monitoring():
    try:
        pods_data = get_kubernetes_data("pods")
        deployments_data = get_kubernetes_data("deployments")
        nodes_data = get_kubernetes_data("nodes")

        pods = []

        for pod in pods_data.get("items", []):
            container_statuses = pod.get("status", {}).get("containerStatuses", [])

            pods.append({
                "name": pod["metadata"]["name"],
                "namespace": pod["metadata"]["namespace"],
                "status": pod.get("status", {}).get("phase", "Unknown"),
                "ready": all(c.get("ready", False) for c in container_statuses),
                "restarts": sum(c.get("restartCount", 0) for c in container_statuses)
            })

        deployments = []

        for deployment in deployments_data.get("items", []):
            status = deployment.get("status", {})
            spec = deployment.get("spec", {})

            deployments.append({
                "name": deployment["metadata"]["name"],
                "namespace": deployment["metadata"]["namespace"],
                "desired": spec.get("replicas", 0),
                "ready": status.get("readyReplicas", 0),
                "available": status.get("availableReplicas", 0)
            })

        nodes = []

        for node in nodes_data.get("items", []):
            conditions = node.get("status", {}).get("conditions", [])
            ready_condition = next(
                (c for c in conditions if c["type"] == "Ready"),
                {}
            )

            nodes.append({
                "name": node["metadata"]["name"],
                "status": ready_condition.get("status", "Unknown"),
                "version": node.get("status", {}).get("nodeInfo", {}).get("kubeletVersion", "Unknown")
            })

        return jsonify({
            "pods": pods,
            "deployments": deployments,
            "nodes": nodes,
            "summary": {
                "total_pods": len(pods),
                "running_pods": sum(p["status"] == "Running" for p in pods),
                "total_deployments": len(deployments),
                "ready_deployments": sum(
                    d["ready"] == d["desired"] for d in deployments
                ),
                "total_nodes": len(nodes),
                "ready_nodes": sum(n["status"] == "True" for n in nodes)
            }
        })

    except (requests.RequestException, OSError) as error:
        app.logger.exception("Kubernetes monitoring request failed")
        return jsonify({
            "error": "Unable to retrieve Kubernetes monitoring data"
        }), 503


# User Service
@app.route("/users", methods=["GET"])
def get_users():
    try:
        response = requests.get(f"{USER_SERVICE_URL}/users", timeout=5)
        return jsonify(response.json()), response.status_code
    except requests.RequestException:
        return jsonify({"error": "User Service is unavailable"}), 503


# Product Service
@app.route("/products", methods=["GET"])
def get_products():
    try:
        response = requests.get(f"{PRODUCT_SERVICE_URL}/products", timeout=5)
        return jsonify(response.json()), response.status_code
    except requests.RequestException:
        return jsonify({"error": "Product Service is unavailable"}), 503


# Order Service
@app.route("/orders", methods=["GET", "POST"])
def handle_orders():
    try:
        if request.method == "GET":
            response = requests.get(f"{ORDER_SERVICE_URL}/orders", timeout=5)
        else:
            response = requests.post(
                f"{ORDER_SERVICE_URL}/orders",
                json=request.get_json(),
                timeout=5
            )

        return jsonify(response.json()), response.status_code

    except requests.RequestException:
        return jsonify({"error": "Order Service is unavailable"}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
