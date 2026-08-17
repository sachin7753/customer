from http.server import BaseHTTPRequestHandler
import json
import os

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        # Load dashboard data if available
        data_path = os.path.join(os.path.dirname(__file__), '..', 'dashboard_data.json')
        if not os.path.exists(data_path):
            data_path = os.path.join(os.path.dirname(__file__), '..', 'dashboard', 'dashboard_data.json')
            
        if os.path.exists(data_path):
            with open(data_path, 'r') as f:
                payload = json.load(f)
            self.wfile.write(json.dumps({"status": "healthy", "kpis": payload.get("kpis", {})}).encode())
        else:
            self.wfile.write(json.dumps({"status": "healthy", "message": "Customer Shopping Analytics API is running"}).encode())
        return
