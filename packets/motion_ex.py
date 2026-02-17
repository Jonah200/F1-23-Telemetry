import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definition
# ============================

# PacketMotionExData: 4*float arrays x9 + 11 floats
# Arrays: suspensionPosition, suspensionVelocity, suspensionAcceleration, wheelSpeed,
# wheelSlipRatio, wheelSlipAngle, wheelLatForce, wheelLongForce, wheelVertForce
MOTION_EX_STRUCT = struct.Struct(
    "<" + "f"*4*8 + "f"*11
)
# Explanation:
# 4*8 floats for 8 wheel arrays (suspensionPos, vel, acc, wheelSpeed, slipRatio,
# slipAngle, latForce, longForce)
# 11 floats: heightOfCOG, localVelocityXYZ (3), angularVelocityXYZ (3),
# angularAccelerationXYZ (3), frontWheelsAngle
# The final wheelVertForce[4] will be handled separately
WHEEL_VERT_FORCE_STRUCT = struct.Struct("<ffff")  # wheelVertForce[4]

# ============================
# Dataclass
# ============================

@dataclass(slots=True)
class PacketMotionExData:
    header: PacketHeader
    suspensionPosition: list[float]
    suspensionVelocity: list[float]
    suspensionAcceleration: list[float]
    wheelSpeed: list[float]
    wheelSlipRatio: list[float]
    wheelSlipAngle: list[float]
    wheelLatForce: list[float]
    wheelLongForce: list[float]
    heightOfCOGAboveGround: float
    localVelocityX: float
    localVelocityY: float
    localVelocityZ: float
    angularVelocityX: float
    angularVelocityY: float
    angularVelocityZ: float
    angularAccelerationX: float
    angularAccelerationY: float
    angularAccelerationZ: float
    frontWheelsAngle: float
    wheelVertForce: list[float]

# ============================
# Parser
# ============================

def parse_motion_ex(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketMotionExData:
    offset = header.STRUCT.size

    vals = MOTION_EX_STRUCT.unpack_from(data, offset)
    offset += MOTION_EX_STRUCT.size

    suspensionPosition = list(vals[0:4])
    suspensionVelocity = list(vals[4:8])
    suspensionAcceleration = list(vals[8:12])
    wheelSpeed = list(vals[12:16])
    wheelSlipRatio = list(vals[16:20])
    wheelSlipAngle = list(vals[20:24])
    wheelLatForce = list(vals[24:28])
    wheelLongForce = list(vals[28:32])

    # Remaining floats
    heightOfCOGAboveGround = vals[32]
    localVelocityX = vals[33]
    localVelocityY = vals[34]
    localVelocityZ = vals[35]
    angularVelocityX = vals[36]
    angularVelocityY = vals[37]
    angularVelocityZ = vals[38]
    angularAccelerationX = vals[39]
    angularAccelerationY = vals[40]
    angularAccelerationZ = vals[41]
    frontWheelsAngle = vals[42]

    # wheelVertForce[4]
    wheelVertForce = list(WHEEL_VERT_FORCE_STRUCT.unpack_from(data, offset))
    offset += WHEEL_VERT_FORCE_STRUCT.size

    return PacketMotionExData(
        header=header,
        suspensionPosition=suspensionPosition,
        suspensionVelocity=suspensionVelocity,
        suspensionAcceleration=suspensionAcceleration,
        wheelSpeed=wheelSpeed,
        wheelSlipRatio=wheelSlipRatio,
        wheelSlipAngle=wheelSlipAngle,
        wheelLatForce=wheelLatForce,
        wheelLongForce=wheelLongForce,
        heightOfCOGAboveGround=heightOfCOGAboveGround,
        localVelocityX=localVelocityX,
        localVelocityY=localVelocityY,
        localVelocityZ=localVelocityZ,
        angularVelocityX=angularVelocityX,
        angularVelocityY=angularVelocityY,
        angularVelocityZ=angularVelocityZ,
        angularAccelerationX=angularAccelerationX,
        angularAccelerationY=angularAccelerationY,
        angularAccelerationZ=angularAccelerationZ,
        frontWheelsAngle=frontWheelsAngle,
        wheelVertForce=wheelVertForce
    )
