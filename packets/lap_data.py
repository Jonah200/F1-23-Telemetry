import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# LapData fields: see C struct for order
LAP_STRUCT = struct.Struct(
    "<I I H B H B H H f f f B B B B B B B B B B B B B B B H H B"
)
# Breakdown of format string:
# I   -> uint32: lastLapTimeInMS
# I   -> uint32: currentLapTimeInMS
# H B -> uint16, uint8: sector1TimeInMS, sector1TimeMinutes
# H B -> uint16, uint8: sector2TimeInMS, sector2TimeMinutes
# H H -> uint16, uint16: deltaToCarInFrontInMS, deltaToRaceLeaderInMS
# f f f -> float: lapDistance, totalDistance, safetyCarDelta
# B x14 -> remaining uint8 fields (positions, penalties, warnings, etc.)
# H H -> pit lane timers (uint16 x2)
# B -> pitStopShouldServePen (uint8)

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class LapData:
    lastLapTimeInMS: int
    currentLapTimeInMS: int
    sector1TimeInMS: int
    sector1TimeMinutes: int
    sector2TimeInMS: int
    sector2TimeMinutes: int
    deltaToCarInFrontInMS: int
    deltaToRaceLeaderInMS: int
    lapDistance: float
    totalDistance: float
    safetyCarDelta: float
    carPosition: int
    currentLapNum: int
    pitStatus: int
    numPitStops: int
    sector: int
    currentLapInvalid: int
    penalties: int
    totalWarnings: int
    cornerCuttingWarnings: int
    numUnservedDriveThroughPens: int
    numUnservedStopGoPens: int
    gridPosition: int
    driverStatus: int
    resultStatus: int
    pitLaneTimerActive: int
    pitLaneTimeInLaneInMS: int
    pitStopTimerInMS: int
    pitStopShouldServePen: int

@dataclass(slots=True)
class PacketLapData:
    header: PacketHeader
    lapData: list[LapData]
    timeTrialPBCarIdx: int
    timeTrialRivalCarIdx: int

# ============================
# Parser
# ============================

def parse_lap_data(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketLapData:
    offset = header.STRUCT.size
    cars = []

    for _ in range(ctx.numCars):
        vals = LAP_STRUCT.unpack_from(data, offset)
        offset += LAP_STRUCT.size
        cars.append(LapData(
            lastLapTimeInMS=vals[0],
            currentLapTimeInMS=vals[1],
            sector1TimeInMS=vals[2],
            sector1TimeMinutes=vals[3],
            sector2TimeInMS=vals[4],
            sector2TimeMinutes=vals[5],
            deltaToCarInFrontInMS=vals[6],
            deltaToRaceLeaderInMS=vals[7],
            lapDistance=vals[8],
            totalDistance=vals[9],
            safetyCarDelta=vals[10],
            carPosition=vals[11],
            currentLapNum=vals[12],
            pitStatus=vals[13],
            numPitStops=vals[14],
            sector=vals[15],
            currentLapInvalid=vals[16],
            penalties=vals[17],
            totalWarnings=vals[18],
            cornerCuttingWarnings=vals[19],
            numUnservedDriveThroughPens=vals[20],
            numUnservedStopGoPens=vals[21],
            gridPosition=vals[22],
            driverStatus=vals[23],
            resultStatus=vals[24],
            pitLaneTimerActive=vals[25],
            pitLaneTimeInLaneInMS=vals[26],
            pitStopTimerInMS=vals[27],
            pitStopShouldServePen=vals[28]
        ))

    # Last two fields
    timeTrialPBCarIdx, timeTrialRivalCarIdx = struct.unpack_from("<B B", data, offset)

    return PacketLapData(
        header=header,
        lapData=cars,
        timeTrialPBCarIdx=timeTrialPBCarIdx,
        timeTrialRivalCarIdx=timeTrialRivalCarIdx
    )
