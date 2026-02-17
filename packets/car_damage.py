import struct
from dataclasses import dataclass
from packets.header import PacketHeader
from packets.ParseContext import ParseContext
# ============================
# Struct definitions
# ============================

# CarDamageData:
CAR_DAMAGE_STRUCT = struct.Struct("<4f 4B 4B 18B")

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class CarDamageData:
    tyresWear: list[float]
    tyresDamage: list[int]
    brakesDamage: list[int]
    frontLeftWingDamage: int
    frontRightWingDamage: int
    rearWingDamage: int
    floorDamage: int
    diffuserDamage: int
    sidepodDamage: int
    drsFault: int
    ersFault: int
    gearBoxDamage: int
    engineDamage: int
    engineMGUHWear: int
    engineESWear: int
    engineCEWear: int
    engineICEWear: int
    engineMGUKWear: int
    engineTCWear: int
    engineBlown: int
    engineSeized: int

@dataclass(slots=True)
class PacketCarDamageData:
    header: PacketHeader
    cars: list[CarDamageData]

# ============================
# Parser
# ============================

def parse_car_damage(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketCarDamageData:
    offset = header.STRUCT.size
    cars = []

    for _ in range(ctx.numCars):
        vals = CAR_DAMAGE_STRUCT.unpack_from(data, offset)
        offset += CAR_DAMAGE_STRUCT.size

        cars.append(CarDamageData(
            tyresWear=list(vals[0:4]),
            tyresDamage=list(vals[4:8]),
            brakesDamage=list(vals[8:12]),
            frontLeftWingDamage=vals[12],
            frontRightWingDamage=vals[13],
            rearWingDamage=vals[14],
            floorDamage=vals[15],
            diffuserDamage=vals[16],
            sidepodDamage=vals[17],
            drsFault=vals[18],
            ersFault=vals[19],
            gearBoxDamage=vals[20],
            engineDamage=vals[21],
            engineMGUHWear=vals[22],
            engineESWear=vals[23],
            engineCEWear=vals[24],
            engineICEWear=vals[25],
            engineMGUKWear=vals[26],
            engineTCWear=vals[27],
            engineBlown=vals[28],
            engineSeized=vals[29],
        ))

    return PacketCarDamageData(
        header=header,
        cars=cars
    )
