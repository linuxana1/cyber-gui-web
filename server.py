#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
⚡ CYBER GUI ULTIMATE 3D ⚡
Web Server Version
"""

from flask import Flask, render_template, request, jsonify
import socket
import requests
import subprocess
import json
import re
from datetime import datetime
import urllib.parse

app = Flask(__name__)

def get_domain(url):
    """استخراج النطاق من الرابط"""
    domain = url.replace('http://', '').replace('https://', '').split('/')[0]
    return domain

def get_ip(domain):
    """الحصول على IP من النطاق"""
    try:
        return socket.gethostbyname(domain)
    except:
        return "UNKNOWN"

def scan_ports(domain):
    """فحص المنافذ المفتوحة (المنافذ الشائعة)"""
    open_ports = []
    common_ports = [21,22,23,25,53,80,110,135,139,143,443,445,993,995,1723,3306,3389,5900,8080,8443]
    
    for port in common_ports:
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            result = sock.connect_ex((domain, port))
            if result == 0:
                open_ports.append(port)
            sock.close()
        except:
            pass
    
    return open_ports

def check_headers(url):
    """تحليل هيدرات الأمان"""
    try:
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        response = requests.get(url, timeout=10, verify=False)
        return dict(response.headers)
    except:
        return {}

def get_service_name(port):
    services = {
        21: "FTP", 22: "SSH", 23: "TELNET", 25: "SMTP", 53: "DNS",
        80: "HTTP", 110: "POP3", 135: "RPC", 139: "NETBIOS", 143: "IMAP",
        443: "HTTPS", 445: "SMB", 993: "IMAPS", 995: "POP3S",
        1723: "PPTP", 3306: "MYSQL", 3389: "RDP", 5900: "VNC", 
        8080: "HTTP-ALT", 8443: "HTTPS-ALT"
    }
    return services.get(port, "UNKNOWN")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/scan', methods=['POST'])
def api_scan():
    data = request.json
    url = data.get('url')
    if not url:
        return jsonify({'error': 'No URL provided'})
    
    domain = get_domain(url)
    ip = get_ip(domain)
    ports = scan_ports(domain)
    headers = check_headers(url)
    
    return jsonify({
        'domain': domain,
        'ip': ip,
        'ports': ports,
        'headers': headers,
        'service_names': {port: get_service_name(port) for port in ports}
    })

@app.route('/api/sql', methods=['POST'])
def api_sql():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'SQL INJECTION MODULE - IN DEVELOPMENT', 'url': url})

@app.route('/api/brute', methods=['POST'])
def api_brute():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'BRUTE FORCE MODULE - IN DEVELOPMENT', 'url': url})

@app.route('/api/fullPort', methods=['POST'])
def api_full_port():
    data = request.json
    url = data.get('url')
    domain = get_domain(url)
    # فحص كل المنافذ (1-65535) - قد يكون بطيئاً
    open_ports = []
    for port in range(1, 1025):  # المنافذ 1-1024 للسرعة
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)
            result = sock.connect_ex((domain, port))
            if result == 0:
                open_ports.append(port)
            sock.close()
        except:
            pass
    return jsonify({'open_ports': open_ports, 'message': 'FULL PORT SCAN COMPLETED'})

@app.route('/api/mass', methods=['POST'])
def api_mass():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'MASS SCAN MODULE - IN DEVELOPMENT', 'url': url})

@app.route('/api/dump', methods=['POST'])
def api_dump():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'SQL DUMP MODULE - IN DEVELOPMENT', 'url': url})

@app.route('/api/ddos', methods=['POST'])
def api_ddos():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'DDoS ATTACK MODULE - SIMULATION ONLY', 'url': url, 'warning': 'For educational purposes only'})

@app.route('/api/save', methods=['POST'])
def api_save():
    data = request.json
    url = data.get('url')
    scan_data = data.get('data', {})
    # حفظ البيانات في ملف
    filename = f"scan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    with open(filename, 'w') as f:
        json.dump(scan_data, f, indent=4)
    return jsonify({'status': 'SAVED', 'filename': filename})

@app.route('/api/pdf', methods=['POST'])
def api_pdf():
    data = request.json
    url = data.get('url')
    return jsonify({'status': 'PDF EXPORT - IN DEVELOPMENT', 'url': url})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
