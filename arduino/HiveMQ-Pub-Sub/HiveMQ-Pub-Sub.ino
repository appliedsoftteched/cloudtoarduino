#include <WiFiS3.h>
#include <PubSubClient.h>

// WiFi credentials
const char* SECRET_SSID = "WIFI USER";
const char* SECRET_OPTIONAL_PASS = "WIFI PASSWORD";

// HiveMQ Free Cluster (no SSL)
const char* mqtt_server = "[HIVE BROKER EP]";  // Free public broker
const int mqtt_port = 8883;  // Non-SSL port
const char* mqtt_client_id = "arduino-uno-r4";

const char* mqtt_user = "[HIVE USER]";     // Add your HiveMQ credentials
const char* mqtt_password = "[HIVE PASSWORD]"; // Add your HiveMQ credentials

WiFiSSLClient wifiClient;  // Regular WiFiClient (no SSL)
PubSubClient client(wifiClient);

unsigned long lastPublish = 0;
const unsigned long publishInterval = 5000;

void setup() {
  Serial.begin(9600);
  while (!Serial) delay(10);
  
  // Connect to WiFi
  WiFi.begin(SECRET_SSID, SECRET_OPTIONAL_PASS);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");
  
  client.setServer(mqtt_server, mqtt_port);
  client.setCallback(messageReceived);
  
  connectMQTT();
}

void loop() {
  if (!client.connected()) {
    connectMQTT();
  }
  client.loop();
  
  if (millis() - lastPublish > publishInterval) {
    publishMessage();
    lastPublish = millis();
  }
}

void connectMQTT() {
  while (!client.connected()) {
    Serial.print("Connecting to HiveMQ...");
    if (client.connect(mqtt_client_id,mqtt_user, mqtt_password)) {  // No username/password needed
      Serial.println(" connected!");
      client.subscribe("test1");
    } else {
      Serial.print(" failed, rc=");
      Serial.println(client.state());
      delay(5000);
    }
  }
}

void publishMessage() {
  String message = "Hello from Arduino! Millis: " + String(millis());
  
  if (client.publish("test2", message.c_str())) {
    Serial.println("Published: " + message);
  } else {
    Serial.println("Publish failed");
  }
}

void messageReceived(char* topic, byte* payload, unsigned int length) {
  String msg = "";
  for (int i = 0; i < length; i++) {
    msg += (char)payload[i];
  }
  Serial.println("Received: " + String(topic) + " -> " + msg);
}