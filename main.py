from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List

app = FastAPI()

# Storage
nodes = []
alerts = []

# Connected websocket clients
connected_clients: List[WebSocket] = []


# Home Route
@app.get("/")
def home():
    return {"message": "Backend Monitoring System Running"}


# Create Node
@app.post("/nodes")
def create_node(node: dict):

    node["id"] = len(nodes) + 1

    nodes.append(node)

    return {
        "message": "Node created successfully",
        "node": node
    }


# Get Nodes
@app.get("/nodes")
def get_nodes():
    return nodes


# Create Alert
@app.post("/alerts")
async def create_alert(alert: dict):

    alert["id"] = len(alerts) + 1

    alerts.append(alert)

    # Send alert to websocket clients
    disconnected_clients = []

    for client in connected_clients:

        try:
            await client.send_json(alert)

        except:
            disconnected_clients.append(client)

    # Remove disconnected clients
    for client in disconnected_clients:
        connected_clients.remove(client)

    return {
        "message": "Alert created successfully",
        "alert": alert
    }


# Get Alerts
@app.get("/alerts")
def get_alerts(severity: str = None):

    if severity:

        filtered_alerts = []

        for alert in alerts:

            if alert.get("severity") == severity:
                filtered_alerts.append(alert)

        return filtered_alerts

    return alerts


# WebSocket Endpoint
@app.websocket("/ws/alerts")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    connected_clients.append(websocket)

    print("WebSocket client connected")

    try:
        while True:
            data = await websocket.receive_text()
            print(data)

    except WebSocketDisconnect:

        connected_clients.remove(websocket)

        print("WebSocket client disconnected")