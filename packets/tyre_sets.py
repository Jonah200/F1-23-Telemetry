import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# TyreSetData: uint8 x8 + int16 + uint8
TYRE_SET_STRUCT = struct.Struct("<B B B B B B B h B")
# Breakdown:
# B -> m_actualTyreCompound
# B -> m_visualTyreCompound
# B -> m_wear
# B -> m_available
# B -> m_recommendedSession
# B -> m_lifeSpan
# B -> m_usableLife
# h -> m_lapDeltaTime (int16)
# B -> m_fitted

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class TyreSetData:
    actualTyreCompound: int
    visualTyreCompound: int
    wear: int
    available: int
    recommendedSession: int
    lifeSpan: int
    usableLife: int
    lapDeltaTime: int
    fitted: int

@dataclass(slots=True)
class PacketTyreSetsData:
    header: PacketHeader
    carIdx: int
    tyreSetData: list[TyreSetData]
    fittedIdx: int

# ============================
# Parser
# ============================

def parse_tyre_sets(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketTyreSetsData:
    offset = header.STRUCT.size

    # carIdx: uint8
    carIdx = struct.unpack_from("<B", data, offset)[0]
    offset += 1

    tyreSetData = []
    for _ in range(20):  # 13 dry + 7 wet
        vals = TYRE_SET_STRUCT.unpack_from(data, offset)
        offset += TYRE_SET_STRUCT.size

        tyreSetData.append(TyreSetData(
            actualTyreCompound=vals[0],
            visualTyreCompound=vals[1],
            wear=vals[2],
            available=vals[3],
            recommendedSession=vals[4],
            lifeSpan=vals[5],
            usableLife=vals[6],
            lapDeltaTime=vals[7],
            fitted=vals[8]
        ))

    # fittedIdx: uint8
    fittedIdx = struct.unpack_from("<B", data, offset)[0]

    return PacketTyreSetsData(
        header=header,
        carIdx=carIdx,
        tyreSetData=tyreSetData,
        fittedIdx=fittedIdx
    )
