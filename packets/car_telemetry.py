import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# CarTelemetryData: uint16, float x3, uint8, int8, uint16, uint8 x2, uint16 x5, float x4, uint8 x4
TELEMETRY_STRUCT = struct.Struct(
    "<H f f f B b H B B H H H H B B B B f f f f B B B B"
)
# Breakdown:
# H -> m_speed
# f f f -> m_throttle, m_steer, m_brake
# B -> m_clutch
# b -> m_gear
# H -> m_engineRPM
# B B -> m_drs, m_revLightsPercent
# H H H H -> m_revLightsBitValue, m_brakesTemperature[0-3]
# B B B B -> m_tyresSurfaceTemperature[0-3]
# B B B B -> m_tyresInnerTemperature[0-3]
# H -> m_engineTemperature
# f f f f -> m_tyresPressure[0-3]
# B B B B -> m_surfaceType[0-3]

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class CarTelemetryData:
    speed: int
    throttle: float
    steer: float
    brake: float
    clutch: int
    gear: int
    engineRPM: int
    drs: int
    revLightsPercent: int
    revLightsBitValue: int
    brakesTemperature: list[int]
    tyresSurfaceTemperature: list[int]
    tyresInnerTemperature: list[int]
    engineTemperature: int
    tyresPressure: list[float]
    surfaceType: list[int]

@dataclass(slots=True)
class PacketCarTelemetryData:
    header: PacketHeader
    cars: list[CarTelemetryData]
    mfdPanelIndex: int
    mfdPanelIndexSecondaryPlayer: int
    suggestedGear: int

# ============================
# Parser
# ============================

def parse_car_telemetry(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketCarTelemetryData:
    offset = header.STRUCT.size
    cars = []

    for _ in range(ctx.numCars):
        vals = TELEMETRY_STRUCT.unpack_from(data, offset)
        offset += TELEMETRY_STRUCT.size

        brakesTemp = list(vals[10:14])
        tyresSurfaceTemp = list(vals[14:18])
        tyresInnerTemp = list(vals[18:22])
        tyresPressure = list(vals[23:27])
        surfaceType = list(vals[27:31])

        cars.append(CarTelemetryData(
            speed=vals[0],
            throttle=vals[1],
            steer=vals[2],
            brake=vals[3],
            clutch=vals[4],
            gear=vals[5],
            engineRPM=vals[6],
            drs=vals[7],
            revLightsPercent=vals[8],
            revLightsBitValue=vals[9],
            brakesTemperature=brakesTemp,
            tyresSurfaceTemperature=tyresSurfaceTemp,
            tyresInnerTemperature=tyresInnerTemp,
            engineTemperature=vals[22],
            tyresPressure=tyresPressure,
            surfaceType=surfaceType
        ))

    mfdPanelIndex, mfdPanelIndexSecondaryPlayer, suggestedGear = struct.unpack_from(
        "<B B b", data, offset
    )

    return PacketCarTelemetryData(
        header=header,
        cars=cars,
        mfdPanelIndex=mfdPanelIndex,
        mfdPanelIndexSecondaryPlayer=mfdPanelIndexSecondaryPlayer,
        suggestedGear=suggestedGear
    )
