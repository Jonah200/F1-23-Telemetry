import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# CarStatusData: uint8 x6, float x3, uint16 x2, uint8 x3, uint16, uint8 x4, int8, float x6, uint8
CAR_STATUS_STRUCT = struct.Struct(
    "<B B B B B f f f H H B B H B B B b f f f B f f f B"
)
# Breakdown:
# B x5 -> tractionControl, antiLockBrakes, fuelMix, frontBrakeBias, pitLimiterStatus
# f x3 -> fuelInTank, fuelCapacity, fuelRemainingLaps
# H x2 -> maxRPM, idleRPM
# B x2 -> maxGears, drsAllowed
# H -> drsActivationDistance
# B x4 -> actualTyreCompound, visualTyreCompound, tyresAgeLaps, vehicleFiaFlags (int8 as b)
# f x6 -> enginePowerICE, enginePowerMGUK, ersStoreEnergy, ersHarvestedThisLapMGUK,
#         ersHarvestedThisLapMGUH, ersDeployedThisLap
# B -> networkPaused

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class CarStatusData:
    tractionControl: int
    antiLockBrakes: int
    fuelMix: int
    frontBrakeBias: int
    pitLimiterStatus: int
    fuelInTank: float
    fuelCapacity: float
    fuelRemainingLaps: float
    maxRPM: int
    idleRPM: int
    maxGears: int
    drsAllowed: int
    drsActivationDistance: int
    actualTyreCompound: int
    visualTyreCompound: int
    tyresAgeLaps: int
    vehicleFiaFlags: int
    enginePowerICE: float
    enginePowerMGUK: float
    ersStoreEnergy: float
    ersDeployMode: int
    ersHarvestedThisLapMGUK: float
    ersHarvestedThisLapMGUH: float
    ersDeployedThisLap: float
    networkPaused: int

@dataclass(slots=True)
class PacketCarStatusData:
    header: PacketHeader
    cars: list[CarStatusData]

# ============================
# Parser
# ============================

def parse_car_status(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketCarStatusData:
    offset = header.STRUCT.size
    cars = []

    for _ in range(ctx.numCars):
        vals = CAR_STATUS_STRUCT.unpack_from(data, offset)
        offset += CAR_STATUS_STRUCT.size

        cars.append(CarStatusData(
            tractionControl=vals[0],
            antiLockBrakes=vals[1],
            fuelMix=vals[2],
            frontBrakeBias=vals[3],
            pitLimiterStatus=vals[4],
            fuelInTank=vals[5],
            fuelCapacity=vals[6],
            fuelRemainingLaps=vals[7],
            maxRPM=vals[8],
            idleRPM=vals[9],
            maxGears=vals[10],
            drsAllowed=vals[11],
            drsActivationDistance=vals[12],
            actualTyreCompound=vals[13],
            visualTyreCompound=vals[14],
            tyresAgeLaps=vals[15],
            vehicleFiaFlags=vals[16],
            enginePowerICE=vals[17],
            enginePowerMGUK=vals[18],
            ersStoreEnergy=vals[19],
            ersDeployMode=vals[20],
            ersHarvestedThisLapMGUK=vals[21],
            ersHarvestedThisLapMGUH=vals[22],
            ersDeployedThisLap=vals[23],
            networkPaused=vals[24]
        ))

    return PacketCarStatusData(
        header=header,
        cars=cars
    )
