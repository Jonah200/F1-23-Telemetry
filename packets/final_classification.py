import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# FinalClassificationData fields:
# uint8 x6, uint32, double, uint8 x3, uint8 x8 x3 (arrays)
FINAL_CLASS_STRUCT = struct.Struct(
    "<B B B B B B I d B B B 8B 8B 8B"
)
# Breakdown:
# B x6 -> m_position, m_numLaps, m_gridPosition, m_points, m_numPitStops, m_resultStatus
# I -> m_bestLapTimeInMS
# d -> m_totalRaceTime
# B x3 -> m_penaltiesTime, m_numPenalties, m_numTyreStints
# 8B -> m_tyreStintsActual[8]
# 8B -> m_tyreStintsVisual[8]
# 8B -> m_tyreStintsEndLaps[8]

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class FinalClassificationData:
    position: int
    numLaps: int
    gridPosition: int
    points: int
    numPitStops: int
    resultStatus: int
    bestLapTimeInMS: int
    totalRaceTime: float
    penaltiesTime: int
    numPenalties: int
    numTyreStints: int
    tyreStintsActual: list[int]
    tyreStintsVisual: list[int]
    tyreStintsEndLaps: list[int]

@dataclass(slots=True)
class PacketFinalClassificationData:
    header: PacketHeader
    numCars: int
    classificationData: list[FinalClassificationData]

# ============================
# Parser
# ============================

def parse_final_classification(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketFinalClassificationData:
    offset = header.STRUCT.size
    numCars = struct.unpack_from("<B", data, offset)[0]
    offset += 1

    classificationData = []

    for _ in range(numCars):
        vals = FINAL_CLASS_STRUCT.unpack_from(data, offset)
        offset += FINAL_CLASS_STRUCT.size

        classificationData.append(FinalClassificationData(
            position=vals[0],
            numLaps=vals[1],
            gridPosition=vals[2],
            points=vals[3],
            numPitStops=vals[4],
            resultStatus=vals[5],
            bestLapTimeInMS=vals[6],
            totalRaceTime=vals[7],
            penaltiesTime=vals[8],
            numPenalties=vals[9],
            numTyreStints=vals[10],
            tyreStintsActual=list(vals[11:19]),
            tyreStintsVisual=list(vals[19:27]),
            tyreStintsEndLaps=list(vals[27:35])
        ))

    return PacketFinalClassificationData(
        header=header,
        numCars=numCars,
        classificationData=classificationData
    )
