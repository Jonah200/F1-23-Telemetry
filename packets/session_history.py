import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# LapHistoryData: uint32, uint16, uint8, uint16, uint8, uint16, uint8, uint8
LAP_HISTORY_STRUCT = struct.Struct("<I H B H B H B B")
# Breakdown:
# I -> m_lapTimeInMS
# H -> m_sector1TimeInMS
# B -> m_sector1TimeMinutes
# H -> m_sector2TimeInMS
# B -> m_sector2TimeMinutes
# H -> m_sector3TimeInMS
# B -> m_sector3TimeMinutes
# B -> m_lapValidBitFlags

# TyreStintHistoryData: uint8 x3
TYRE_STINT_STRUCT = struct.Struct("<B B B")
# m_endLap, m_tyreActualCompound, m_tyreVisualCompound

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class LapHistoryData:
    lapTimeInMS: int
    sector1TimeInMS: int
    sector1TimeMinutes: int
    sector2TimeInMS: int
    sector2TimeMinutes: int
    sector3TimeInMS: int
    sector3TimeMinutes: int
    lapValidBitFlags: int

@dataclass(slots=True)
class TyreStintHistoryData:
    endLap: int
    tyreActualCompound: int
    tyreVisualCompound: int

@dataclass(slots=True)
class PacketSessionHistoryData:
    header: PacketHeader
    carIdx: int
    numLaps: int
    numTyreStints: int
    bestLapTimeLapNum: int
    bestSector1LapNum: int
    bestSector2LapNum: int
    bestSector3LapNum: int
    lapHistoryData: list[LapHistoryData]
    tyreStintsHistoryData: list[TyreStintHistoryData]

# ============================
# Parser
# ============================

def parse_session_history(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketSessionHistoryData:
    offset = header.STRUCT.size

    carIdx, numLaps, numTyreStints = struct.unpack_from("<B B B", data, offset)
    offset += 3

    bestLapTimeLapNum, bestSector1LapNum, bestSector2LapNum, bestSector3LapNum = struct.unpack_from("<B B B B", data, offset)
    offset += 4

    lapHistoryData = []
    for _ in range(max(numLaps, 100)):  # max 100 laps
        vals = LAP_HISTORY_STRUCT.unpack_from(data, offset)
        offset += LAP_HISTORY_STRUCT.size

        lapHistoryData.append(LapHistoryData(
            lapTimeInMS=vals[0],
            sector1TimeInMS=vals[1],
            sector1TimeMinutes=vals[2],
            sector2TimeInMS=vals[3],
            sector2TimeMinutes=vals[4],
            sector3TimeInMS=vals[5],
            sector3TimeMinutes=vals[6],
            lapValidBitFlags=vals[7]
        ))

    tyreStintsHistoryData = []
    for _ in range(max(numTyreStints, 8)):  # max 8 tyre stints
        vals = TYRE_STINT_STRUCT.unpack_from(data, offset)
        offset += TYRE_STINT_STRUCT.size

        tyreStintsHistoryData.append(TyreStintHistoryData(
            endLap=vals[0],
            tyreActualCompound=vals[1],
            tyreVisualCompound=vals[2]
        ))

    return PacketSessionHistoryData(
        header=header,
        carIdx=carIdx,
        numLaps=numLaps,
        numTyreStints=numTyreStints,
        bestLapTimeLapNum=bestLapTimeLapNum,
        bestSector1LapNum=bestSector1LapNum,
        bestSector2LapNum=bestSector2LapNum,
        bestSector3LapNum=bestSector3LapNum,
        lapHistoryData=lapHistoryData,
        tyreStintsHistoryData=tyreStintsHistoryData
    )
