HEADER_FMT = "<HBBBBBQfIIBB"
CAR_FMT = "<HfffBbHBBH4H4B4BH4f4B"
HEADER_FIELDS = [
    "packetFormat", "gameYear", "gameMajorVersion",
    "gameMinorVersion", "packetVersion", "packetId",
    "sessionUID", "sessionTime", "frameIdentifier",
    "overallFrameIdentifier", "playerCarIndex",
    "secondaryPlayerCarIndex"
]

CAR_FIELDS = [
    "speed", "throttle", "steer", "brake",
    "clutch", "gear", "engineRPM", "drs",
    "revLightsPercent", "revLightsBitValue",
    "brakesTemperature", "tyresSurfaceTemperature",
    "tyresInnerTemperature", "engineTemperature",
    "tyresPressure", "surfaceType"
]
import struct

HEADER_STRUCT = struct.Struct("<HBBBBBQfIIBB")
CAR_STRUCT    = struct.Struct("<HfffBbHBBH4H4B4BH4f4B")

def parse_packet(data: bytes):
    offset = 0

    # ---- Header ----
    header_vals = HEADER_STRUCT.unpack_from(data, offset)
    offset += HEADER_STRUCT.size

    header = dict(zip(HEADER_FIELDS, header_vals))

    # ---- 22 Cars ----
    cars = []
    for _ in range(22):
        vals = CAR_STRUCT.unpack_from(data, offset)
        offset += CAR_STRUCT.size

        car = {
            "speed": vals[0],
            "throttle": vals[1],
            "steer": vals[2],
            "brake": vals[3],
            "clutch": vals[4],
            "gear": vals[5],
            "engineRPM": vals[6],
            "drs": vals[7],
            "revLightsPercent": vals[8],
            "revLightsBitValue": vals[9],
            "brakesTemperature": vals[10:14],
            "tyresSurfaceTemperature": vals[14:18],
            "tyresInnerTemperature": vals[18:22],
            "engineTemperature": vals[22],
            "tyresPressure": vals[23:27],
            "surfaceType": vals[27:31],
        }

        cars.append(car)

    # ---- Footer ----
    mfd1, mfd2, suggestedGear = struct.unpack_from("<BBb", data, offset)

    return {
        "header": header,
        "cars": cars,
        "mfdPanelIndex": mfd1,
        "mfdPanelIndexSecondaryPlayer": mfd2,
        "suggestedGear": suggestedGear
    }
import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 20777))

print("Listening for telemetry...")

while True:
    data, addr = sock.recvfrom(2048)
    packet = parse_packet(data)

    player_idx = packet["header"]["playerCarIndex"]
    player_car = packet["cars"][player_idx]

    # print("Speed:", player_car["speed"], "km/h",
    #       "RPM:", player_car["engineRPM"],
    #       "Gear:", player_car["gear"])
    print(packet)