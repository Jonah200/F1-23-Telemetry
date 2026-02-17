import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# ParticipantData: uint8 x10 + 48-byte UTF-8 name
PARTICIPANT_STRUCT = struct.Struct("<B B B B B B B 48s B B B B")
# Breakdown:
# B x7: aiControlled, driverId, networkId, teamId, myTeam, raceNumber, nationality
# 48s: name
# B x4: yourTelemetry, showOnlineNames, platform, padding (last byte if needed)

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class ParticipantData:
    aiControlled: int
    driverId: int
    networkId: int
    teamId: int
    myTeam: int
    raceNumber: int
    nationality: int
    name: str
    yourTelemetry: int
    showOnlineNames: int
    platform: int

@dataclass(slots=True)
class PacketParticipantsData:
    header: PacketHeader
    numActiveCars: int
    participants: list[ParticipantData]

# ============================
# Parser
# ============================

def parse_participants(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketParticipantsData:
    offset = header.STRUCT.size

    # Number of active cars
    numActiveCars = struct.unpack_from("<B", data, offset)[0]
    if numActiveCars != ctx.numCars:
        print(f"ctx.numCars updated from {ctx.numCars} to {numActiveCars}")
        ctx.numCars = numActiveCars # This packet is the authoritative packet for numCars
    offset += 1

    participants = []
    for _ in range(numActiveCars):
        vals = PARTICIPANT_STRUCT.unpack_from(data, offset)
        offset += PARTICIPANT_STRUCT.size

        name_bytes = vals[7]
        # Decode UTF-8 and strip null bytes
        name = name_bytes.split(b'\x00', 1)[0].decode("utf-8")

        participants.append(ParticipantData(
            aiControlled=vals[0],
            driverId=vals[1],
            networkId=vals[2],
            teamId=vals[3],
            myTeam=vals[4],
            raceNumber=vals[5],
            nationality=vals[6],
            name=name,
            yourTelemetry=vals[8],
            showOnlineNames=vals[9],
            platform=vals[10]
        ))

    return PacketParticipantsData(
        header=header,
        numActiveCars=numActiveCars,
        participants=participants
    )
