import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# CarSetupData fields:
# 8 uint8, 4 floats, 8 uint8, 4 floats, 1 uint8, 1 float
CAR_SETUP_STRUCT = struct.Struct(
    "<B B B B f f f f B B B B B B B B f f f f B f"
)
# Breakdown:
# B x4 -> frontWing, rearWing, onThrottle, offThrottle
# f x4 -> frontCamber, rearCamber, frontToe, rearToe
# B x8 -> frontSuspension, rearSuspension, frontAntiRollBar, rearAntiRollBar,
#         frontSuspensionHeight, rearSuspensionHeight, brakePressure, brakeBias
# f x4 -> rearLeftTyrePressure, rearRightTyrePressure, frontLeftTyrePressure, frontRightTyrePressure
# B -> ballast
# f -> fuelLoad

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class CarSetupData:
    frontWing: int
    rearWing: int
    onThrottle: int
    offThrottle: int
    frontCamber: float
    rearCamber: float
    frontToe: float
    rearToe: float
    frontSuspension: int
    rearSuspension: int
    frontAntiRollBar: int
    rearAntiRollBar: int
    frontSuspensionHeight: int
    rearSuspensionHeight: int
    brakePressure: int
    brakeBias: int
    rearLeftTyrePressure: float
    rearRightTyrePressure: float
    frontLeftTyrePressure: float
    frontRightTyrePressure: float
    ballast: int
    fuelLoad: float

@dataclass(slots=True)
class PacketCarSetupData:
    header: PacketHeader
    carSetups: list[CarSetupData]

# ============================
# Parser
# ============================

def parse_car_setup(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketCarSetupData:
    offset = header.STRUCT.size
    carSetups = []

    for _ in range(ctx.numCars):
        vals = CAR_SETUP_STRUCT.unpack_from(data, offset)
        offset += CAR_SETUP_STRUCT.size

        carSetups.append(CarSetupData(
            frontWing=vals[0],
            rearWing=vals[1],
            onThrottle=vals[2],
            offThrottle=vals[3],
            frontCamber=vals[4],
            rearCamber=vals[5],
            frontToe=vals[6],
            rearToe=vals[7],
            frontSuspension=vals[8],
            rearSuspension=vals[9],
            frontAntiRollBar=vals[10],
            rearAntiRollBar=vals[11],
            frontSuspensionHeight=vals[12],
            rearSuspensionHeight=vals[13],
            brakePressure=vals[14],
            brakeBias=vals[15],
            rearLeftTyrePressure=vals[16],
            rearRightTyrePressure=vals[17],
            frontLeftTyrePressure=vals[18],
            frontRightTyrePressure=vals[19],
            ballast=vals[20],
            fuelLoad=vals[21]
        ))

    return PacketCarSetupData(
        header=header,
        carSetups=carSetups
    )
