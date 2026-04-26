# File: mqtt_module.py
import paho.mqtt.client as mqtt
import json

# Cấu hình Broker (Bạn có thể dùng Broker miễn phí để test)
MQTT_BROKER = "broker.hivemq.com"
MQTT_PORT = 1883
TOPIC_NHAN_DO_AM = "duan_caytrong/sensors/humidity"
TOPIC_GUI_LENH = "duan_caytrong/pump/control"

def on_connect(client, userdata, flags, rc):
    print(f"✅ Đã kết nối với Broker (Mã: {rc})")
    # Đăng ký nhận dữ liệu từ cảm biến
    client.subscribe(TOPIC_NHAN_DO_AM)

def gui_lenh_tuoi(client, thoi_gian):
    # Đóng gói lệnh thành JSON để gửi xuống ESP32
    message = {"pump_time": round(thoi_gian, 2), "unit": "seconds"}
    client.publish(TOPIC_GUI_LENH, json.dumps(message))
    print(f"📤 Đã gửi lệnh tưới: {message} xuống thiết bị.")

def khoi_tao_mqtt():
    client = mqtt.Client()
    client.on_connect = on_connect
    client.connect(MQTT_BROKER, MQTT_PORT, 60)
    return client