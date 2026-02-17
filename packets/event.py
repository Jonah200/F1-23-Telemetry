import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Structs for event types
# ============================

FASTEST_LAP_STRUCT = struct.Struct("<B f")      # vehicleIdx + lapTime
RETIREMENT_STRUCT = struct.Struct("<B")         # vehicleIdx
TEAMMATE_STRUCT = struct.Struct("<B")           # vehicleIdx
RACE_WINNER_STRUCT = struct.Struct("<B")        # vehicleIdx
PENALTY_STRUCT = struct.Struct("<B B B B B B B")  # penaltyType, infringementType, vehicleIdx, otherVehicleIdx, time, lapNum, placesGained
SPEED_TRAP_STRUCT = struct.Struct("<B f B B B f") # vehicleIdx, speed, isOverallFastest, isDriverFastest, fastestVehicleIdxInSession, fastestSpeedInSession
START_LIGHTS_STRUCT = struct.Struct("<B")      # numLights
DRIVE_THROUGH_STRUCT = struct.Struct("<B")     # vehicleIdx
STOP_GO_STRUCT = struct.Struct("<B")           # vehicleIdx
FLASHBACK_STRUCT = struct.Struct("<I f")       # flashbackFrameIdentifier, flashbackSessionTime
BUTTONS_STRUCT = struct.Struct("<I")           # buttonStatus
OVERTAKE_STRUCT = struct.Struct("<B B")        # overtakingVehicleIdx, beingOvertakenVehicleIdx

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class FastestLapEvent:
    vehicleIdx: int
    lapTime: float

@dataclass(slots=True)
class RetirementEvent:
    vehicleIdx: int

@dataclass(slots=True)
class TeamMateInPitsEvent:
    vehicleIdx: int

@dataclass(slots=True)
class RaceWinnerEvent:
    vehicleIdx: int

@dataclass(slots=True)
class PenaltyEvent:
    penaltyType: int
    infringementType: int
    vehicleIdx: int
    otherVehicleIdx: int
    time: int
    lapNum: int
    placesGained: int

@dataclass(slots=True)
class SpeedTrapEvent:
    vehicleIdx: int
    speed: float
    isOverallFastestInSession: int
    isDriverFastestInSession: int
    fastestVehicleIdxInSession: int
    fastestSpeedInSession: float

@dataclass(slots=True)
class StartLightsEvent:
    numLights: int

@dataclass(slots=True)
class DriveThroughPenaltyServedEvent:
    vehicleIdx: int

@dataclass(slots=True)
class StopGoPenaltyServedEvent:
    vehicleIdx: int

@dataclass(slots=True)
class FlashbackEvent:
    flashbackFrameIdentifier: int
    flashbackSessionTime: float

@dataclass(slots=True)
class ButtonsEvent:
    buttonStatus: int

@dataclass(slots=True)
class OvertakeEvent:
    overtakingVehicleIdx: int
    beingOvertakenVehicleIdx: int

@dataclass(slots=True)
class PacketEventData:
    header: PacketHeader
    eventStringCode: str
    eventDetails: object  # one of the above event classes

# ============================
# Parser
# ============================

def parse_event(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketEventData:
    offset = header.STRUCT.size

    # Event string code: 4 bytes ASCII
    event_code_bytes = struct.unpack_from("<4s", data, offset)[0]
    event_code = event_code_bytes.decode("ascii")
    offset += 4

    # Dispatch to the correct event parser
    if event_code == "FTLP":
        vals = FASTEST_LAP_STRUCT.unpack_from(data, offset)
        details = FastestLapEvent(vehicleIdx=vals[0], lapTime=vals[1])
    elif event_code == "RTMT":
        vals = RETIREMENT_STRUCT.unpack_from(data, offset)
        details = RetirementEvent(vehicleIdx=vals[0])
    elif event_code == "TMPT":
        vals = TEAMMATE_STRUCT.unpack_from(data, offset)
        details = TeamMateInPitsEvent(vehicleIdx=vals[0])
    elif event_code == "RCWN":
        vals = RACE_WINNER_STRUCT.unpack_from(data, offset)
        details = RaceWinnerEvent(vehicleIdx=vals[0])
    elif event_code == "PENA":
        vals = PENALTY_STRUCT.unpack_from(data, offset)
        details = PenaltyEvent(*vals)
    elif event_code == "SPTP":
        vals = SPEED_TRAP_STRUCT.unpack_from(data, offset)
        details = SpeedTrapEvent(*vals)
    elif event_code == "STLG":
        vals = START_LIGHTS_STRUCT.unpack_from(data, offset)
        details = StartLightsEvent(*vals)
    elif event_code == "DTSV":
        vals = DRIVE_THROUGH_STRUCT.unpack_from(data, offset)
        details = DriveThroughPenaltyServedEvent(*vals)
    elif event_code == "SGSV":
        vals = STOP_GO_STRUCT.unpack_from(data, offset)
        details = StopGoPenaltyServedEvent(*vals)
    elif event_code == "FLBK":
        vals = FLASHBACK_STRUCT.unpack_from(data, offset)
        details = FlashbackEvent(*vals)
    elif event_code == "BUTN":
        vals = BUTTONS_STRUCT.unpack_from(data, offset)
        details = ButtonsEvent(*vals)
    elif event_code == "OVTK":
        vals = OVERTAKE_STRUCT.unpack_from(data, offset)
        details = OvertakeEvent(*vals)
    else:
        details = None  # Unknown or unsupported event
        # You could store raw bytes if needed: data[offset:]

    return PacketEventData(
        header=header,
        eventStringCode=event_code,
        eventDetails=details
    )
