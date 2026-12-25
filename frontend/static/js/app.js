// Initialize dashboard
async function initializeDashboard() {

    await Promise.all([
        checkAllServices(),
        loadProducts(),
        loadUsers(),
        loadOrders(),
        loadKubernetesMonitoring()
    ]);
}
const API_URL = "http://localhost:5000";

// Service health monitoring
async function checkServiceHealth(endpoint, statusElement) {
    const element = document.getElementById(statusElement);

    try {
        const response = await fetch(`${API_URL}${endpoint}`);

        if (!response.ok) {
            throw new Error("Service unavailable");
        }

        element.textContent = "Operational";
        element.classList.remove("offline");
        element.classList.add("online");

        return true;

    } catch (error) {
        element.textContent = "Offline";
        element.classList.remove("online");
        element.classList.add("offline");

        return false;
    }
}


// Check all services
async function checkAllServices() {
    const results = await Promise.all([
        checkServiceHealth("/health", "gatewayStatus"),
        checkServiceHealth("/users", "userStatus"),
        checkServiceHealth("/products", "productStatus"),
        checkServiceHealth("/orders", "orderStatus")
    ]);

    const healthyCount = results.filter(Boolean).length;

    document.getElementById("healthyServices").textContent =
        healthyCount;
}


// Fetch products
async function loadProducts() {
    const table = document.getElementById("productsTable");

    try {
        const response = await fetch(`${API_URL}/products`);

        if (!response.ok) {
            throw new Error("Unable to fetch products");
        }

        const products = await response.json();

        document.getElementById("totalProducts").textContent =
            products.length;

        table.innerHTML = "";

        products.forEach(product => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${product.id}</td>
                <td>${product.name}</td>
                <td>${product.category}</td>
                <td>${Number(product.price).toLocaleString()}</td>
            `;

            table.appendChild(row);
        });

    } catch (error) {
        table.innerHTML = `
            <tr>
                <td colspan="4">Unable to load products</td>
            </tr>
        `;

        document.getElementById("totalProducts").textContent = "--";
    }
}


// Fetch users
async function loadUsers() {
    const table = document.getElementById("usersTable");

    try {
        const response = await fetch(`${API_URL}/users`);

        if (!response.ok) {
            throw new Error("Unable to fetch users");
        }

        const users = await response.json();

        table.innerHTML = "";

        users.forEach(user => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${user.id}</td>
                <td>${user.name}</td>
            `;

            table.appendChild(row);
        });

    } catch (error) {
        table.innerHTML = `
            <tr>
                <td colspan="2">Unable to load users</td>
            </tr>
        `;
    }
}


// Fetch orders
async function loadOrders() {
    const table = document.getElementById("ordersTable");

    try {
        const response = await fetch(`${API_URL}/orders`);

        if (!response.ok) {
            throw new Error("Unable to fetch orders");
        }

        const orders = await response.json();

        document.getElementById("totalOrders").textContent =
            orders.length;

        table.innerHTML = "";

        if (orders.length === 0) {
            table.innerHTML = `
                <tr>
                    <td colspan="6">No orders available yet</td>
                </tr>
            `;
            return;
        }

        orders.forEach(order => {
            const row = document.createElement("tr");

            row.innerHTML = `
                <td>#${order.order_id}</td>
                <td>${order.customer_name}</td>
                <td>${order.product_name}</td>
                <td>${order.quantity}</td>
                <td>${Number(order.total_price).toLocaleString()}</td>
                <td>${order.status}</td>
            `;

            table.appendChild(row);
        });

    } catch (error) {
        table.innerHTML = `
            <tr>
                <td colspan="6">Unable to load orders</td>
            </tr>
        `;

        document.getElementById("totalOrders").textContent = "--";
    }
}


// Create a new order
document.getElementById("orderForm").addEventListener("submit", async (event) => {

    event.preventDefault();

    const message = document.getElementById("orderMessage");

    const customerName =
        document.getElementById("customerName").value.trim();

    const productId =
        Number(document.getElementById("productId").value);

    const quantity =
        Number(document.getElementById("quantity").value);

    message.textContent = "Creating order...";

    try {
        const response = await fetch(`${API_URL}/orders`, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                customer_name: customerName,
                product_id: productId,
                quantity: quantity
            })
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Order creation failed");
        }

        message.textContent =
            `Order #${result.order_id} created successfully!`;

        message.style.color = "#27845b";

        document.getElementById("orderForm").reset();

        await loadOrders();

    } catch (error) {
        message.textContent = error.message;
        message.style.color = "#c75d68";
    }
});



// Fetch Kubernetes monitoring data
function escapeK8s(value) {
    return String(value ?? "").replace(/[&<>"']/g, char => ({
        "&": "&amp;", "<": "&lt;", ">": "&gt;",
        '"': "&quot;", "'": "&#39;"
    })[char]);
}

async function loadKubernetesMonitoring() {
    try {
        const response = await fetch(`${API_URL}/k8s/monitoring`);

        if (!response.ok) {
            throw new Error("Unable to fetch Kubernetes monitoring data");
        }

        const data = await response.json();

        document.getElementById("totalPods").textContent =
            `${data.summary.running_pods}/${data.summary.total_pods}`;

        document.getElementById("totalDeployments").textContent =
            `${data.summary.ready_deployments}/${data.summary.total_deployments}`;

        document.getElementById("totalNodes").textContent =
            `${data.summary.ready_nodes}/${data.summary.total_nodes}`;

        const podRows = data.pods.map(p => `
            <tr>
                <td>${escapeK8s(p.name)}</td>
                <td>${escapeK8s(p.namespace)}</td>
                <td>${escapeK8s(p.status)}</td>
                <td>${p.ready ? "Ready" : "Not Ready"}</td>
                <td>${p.restarts}</td>
            </tr>`).join("");

        const deploymentRows = data.deployments.map(d => `
            <tr>
                <td>${escapeK8s(d.name)}</td>
                <td>${escapeK8s(d.namespace)}</td>
                <td>${d.ready}/${d.desired}</td>
                <td>${d.available}</td>
            </tr>`).join("");

        const nodeRows = data.nodes.map(n => `
            <tr>
                <td>${escapeK8s(n.name)}</td>
                <td>${n.status === "True" ? "Ready" : "Not Ready"}</td>
                <td>${escapeK8s(n.version)}</td>
            </tr>`).join("");

        document.getElementById("k8sPodsTable").innerHTML =
            podRows || '<tr><td colspan="5">No pods found</td></tr>';

        document.getElementById("k8sDeploymentsTable").innerHTML =
            deploymentRows || '<tr><td colspan="4">No deployments found</td></tr>';

        document.getElementById("k8sNodesTable").innerHTML =
            nodeRows || '<tr><td colspan="3">No nodes found</td></tr>';

    } catch (error) {
        console.error("Kubernetes monitoring error:", error);

        ["totalPods", "totalDeployments", "totalNodes"].forEach(id => {
            document.getElementById(id).textContent = "--";
        });

        ["k8sPodsTable", "k8sDeploymentsTable", "k8sNodesTable"].forEach(id => {
            document.getElementById(id).innerHTML =
                '<tr><td>Monitoring data unavailable</td></tr>';
        });
    }
}

// Initialize dashboard
async function initializeDashboard() {

    await Promise.all([
        checkAllServices(),
        loadProducts(),
        loadUsers(),
        loadOrders(),
        loadKubernetesMonitoring()
    ]);
}


// Initial load
initializeDashboard();


// Refresh dashboard every 10 seconds
setInterval(initializeDashboard, 10000);
