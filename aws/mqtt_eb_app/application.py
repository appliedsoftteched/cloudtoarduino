# application.py
import os, json, time, uuid, logging, socket
from flask import Flask, request, jsonify
import paho.mqtt.client as paho
from paho import mqtt
from threading import Lock

LOG = logging.getLogger()
LOG.setLevel(logging.INFO)

app = Flask(__name__)

def getenv_int(name, default):
    v = os.getenv(name, "").strip().rstrip(",")
    try:
        return int(v)
    except Exception:
        return default

MQTT_HOST = os.getenv("MQTT_HOST", "").strip() or None
MQTT_PORT = 8883
MQTT_USER = os.getenv("MQTT_USER", "").strip() or None
MQTT_PASS = os.getenv("MQTT_PASS", "").strip() or None
MQTT_TOPIC_TEMPLATE = os.getenv("MQTT_TOPIC_TEMPLATE", "devices/{deviceId}/commands")
MQTT_QOS = getenv_int("MQTT_QOS", 1)
CLIENT_ID_PREFIX = os.getenv("MQTT_CLIENT_ID_PREFIX", "eb-pub")

mqtt_client = None
client_lock = Lock()

def make_client():
    client_id = f"{CLIENT_ID_PREFIX}-{uuid.uuid4().hex[:8]}"
    client = paho.Client(client_id=client_id, userdata=None, protocol=paho.MQTTv5)
    client.on_connect = lambda c,u,f,rc,props=None: LOG.info("MQTT connected rc=%s", rc)
    client.on_disconnect = lambda c,u,rc,props=None: LOG.info("MQTT disconnected rc=%s", rc)
    client.on_publish = lambda c,u,mid,props=None: LOG.info("MQTT published mid=%s", mid)
    try:
        client.tls_set(tls_version=mqtt.client.ssl.PROTOCOL_TLS)
    except Exception:
        LOG.debug("tls_set() may not be supported on this platform")
    if MQTT_USER and MQTT_PASS: client.username_pw_set(MQTT_USER, MQTT_PASS)
    client.reconnect_delay_set(min_delay=1, max_delay=60)
    return client

def ensure_client_connected():
    global mqtt_client
    with client_lock:
        if mqtt_client is None:
            if not MQTT_HOST:
                raise RuntimeError("MQTT_HOST not configured")
            mqtt_client = make_client()
            mqtt_client.connect(MQTT_HOST, MQTT_PORT, keepalive=60)
            mqtt_client.loop_start()
            LOG.info("Started MQTT client loop")

@app.route("/publish", methods=["POST"])
def publish_route():
    try:
        payload = request.get_json(force=True)
    except Exception as e:
        return jsonify({"error":"invalid json","details":str(e)}),400
    if not isinstance(payload, dict):
        return jsonify({"error":"invalid body"}),400
    deviceId = payload.get("deviceId")
    if not deviceId or not isinstance(deviceId, str):
        return jsonify({"error":"deviceId required"}),400
    topic = MQTT_TOPIC_TEMPLATE.format(deviceId=deviceId)
    out = {"deviceId": deviceId, "state": payload.get("state",""), "message": payload.get("message",""), "ts": int(time.time())}
    try:
        ensure_client_connected()
    except Exception as e:
        LOG.exception("MQTT connect failed")
        return jsonify({"error":"mqtt_connect_failed","details":str(e)}),502
    info = mqtt_client.publish(topic, json.dumps(out), qos=MQTT_QOS)
    waited = 0.0
    while not info.is_published() and waited < 2.0:
        time.sleep(0.05); waited += 0.05
    return jsonify({"status":"ok","topic":topic}),200

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status":"ok","host":socket.gethostname()}), 200

# **CRITICAL**: expose WSGI callable for Elastic Beanstalk / Gunicorn
application = app

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
