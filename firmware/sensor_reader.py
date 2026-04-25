import time
import json
import hashlib
import hmac
import uuid

def read_sensor_dark():
    # Step 1: Dark current
    return [0.0] * 8

def read_sensor_white():
    # Step 2: White tile
    return [1.0] * 8

def read_barcode():
    # Step 3: Lot scan
    return "LOT123"

def load_lot_ref(lot_id):
    try:
        with open("firmware/calibration/lot_ref.json", "r") as f:
            return json.load(f).get(lot_id, {})
    except Exception:
        return {}

def read_temp():
    # Step 4: Temp read
    return 25.0

def get_temp_factor(temp):
    try:
        with open("firmware/calibration/temp_curves.json", "r") as f:
            curves = json.load(f)
            return curves.get(str(temp), 1.0)
    except Exception:
        return 1.0

def read_sensor_strip():
    # Step 5: Strip read (3 reads averaged)
    reads = []
    for _ in range(3):
        reads.append([0.5] * 8)
        time.sleep(0.5)
    return [sum(x) / 3 for x in zip(*reads)]

def normalize(r, d, w, t_factor):
    return [(r[i] - d[i]) / (w[i] - d[i]) * t_factor for i in range(8)]

def sign_payload(payload, secret):
    msg = json.dumps(payload, sort_keys=True).encode("utf-8")
    return hmac.new(secret.encode("utf-8"), msg, hashlib.sha256).hexdigest()

def main():
    device_id = "pi-device-001"
    import os
    secret = os.environ.get("HMAC_SECRET", "default-secret")

    print("Step 1: Dark current")
    D = read_sensor_dark()

    print("Step 2: White tile")
    W = read_sensor_white()

    print("Step 3: Lot scan")
    lot_id = read_barcode()
    lot_ref = load_lot_ref(lot_id)

    print("Step 4: Temp read")
    temp = read_temp()
    t_factor = get_temp_factor(temp)

    print("Step 5: Strip read")
    R = read_sensor_strip()

    norm = normalize(R, D, W, t_factor)

    payload = {
        "device_id": device_id,
        "timestamp": time.time(),
        "nonce": str(uuid.uuid4()),
        "normalized_reads": norm,
        "lot_id": lot_id,
        "temp": temp
    }

    signature = sign_payload(payload, secret)
    payload["signature"] = signature

    print("Payload generated:", payload)

if __name__ == "__main__":
    main()
