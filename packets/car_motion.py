import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

MOTION_STRUCT = struct.Struct("<ffffffhhhhhhffffff")

@dataclass(slots=True)
class CarMotionData:
    worldPositionX: float
    worldPositionY: float
    worldPositionZ: float
    worldVelocityX: float
    worldVelocityY: float
    worldVelocityZ: float
    worldForwardDirX: float
    worldForwardDirY: float
    worldForwardDirZ: float
    worldRightDirX: float
    worldRightDirY: float
    worldRightDirZ: float
    gForceLateral: float
    gForceLongitudinal: float
    gForceVertical: float
    yaw: float
    pitch: float
    roll: float

@dataclass(slots=True)
class PacketMotionData:
    header: PacketHeader
    cars: list[CarMotionData]

def norm16(x: int) -> float:
    return x / 32767.0

def parse_motion(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketMotionData:
    offset = header.STRUCT.size
    cars = []

    for _ in range(ctx.numCars):
        vals = MOTION_STRUCT.unpack_from(data, offset)
        offset += MOTION_STRUCT.size

        cars.append(CarMotionData(
            worldPositionX=vals[0],
            worldPositionY=vals[1],
            worldPositionZ=vals[2],
            worldVelocityX=vals[3],
            worldVelocityY=vals[4],
            worldVelocityZ=vals[5],
            worldForwardDirX=norm16(vals[6]),
            worldForwardDirY=norm16(vals[7]),
            worldForwardDirZ=norm16(vals[8]),
            worldRightDirX=norm16(vals[9]),
            worldRightDirY=norm16(vals[10]),
            worldRightDirZ=norm16(vals[11]),
            gForceLateral=vals[12],
            gForceLongitudinal=vals[13],
            gForceVertical=vals[14],
            yaw=vals[15],
            pitch=vals[16],
            roll=vals[17]
        ))

    return PacketMotionData(
        header=header,
        cars=cars
    )
