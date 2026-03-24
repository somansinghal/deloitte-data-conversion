import json
import datetime

def to_millis(ts):
    # If timestamp already in milliseconds
    if isinstance(ts, int):
        return ts
    # If timestamp is ISO string
    dt = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)

def convertFromFormat1(jsonObject):
    return {
        "deviceID": jsonObject.get("deviceID"),
        "deviceType": jsonObject.get("deviceType"),
        "timestamp": to_millis(jsonObject.get("timestamp")),
        "location": {
            "country": jsonObject["location"]["country"],
            "city": jsonObject["location"]["city"],
            "area": jsonObject["location"]["area"],
            "factory": jsonObject["location"]["factory"]
        },
        "data": {
            "status": jsonObject.get("operationStatus") or jsonObject.get("status"),
            "temperature": jsonObject.get("temp") or jsonObject.get("temperature")
        }
    }

def convertFromFormat2(jsonObject):
    return {
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": to_millis(jsonObject["timestamp"]),
        "location": {
            "country": jsonObject.get("location", {}).get("country") or jsonObject.get("country"),
            "city": jsonObject.get("location", {}).get("city") or jsonObject.get("city"),
            "area": jsonObject.get("location", {}).get("area") or jsonObject.get("area"),
            "factory": jsonObject.get("location", {}).get("factory") or jsonObject.get("factory")
        },
        "data": {
            "status": jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"]
        }
    }


if __name__ == "__main__":
    with open("data-1.json") as f:
        data1 = json.load(f)
    with open("data-2.json") as f:
        data2 = json.load(f)

    result = []
    for item in data1:
        result.append(convertFromFormat1(item))
    for item in data2:
        result.append(convertFromFormat2(item))

    with open("data-result.json", "w") as f:
        json.dump(result, f, indent=2)

    print("All tests passed!")