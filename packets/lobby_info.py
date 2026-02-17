import struct
from dataclasses import dataclass
from .header import PacketHeader
from .ParseContext import ParseContext

# ============================
# Struct definitions
# ============================

# LobbyInfoData: uint8 x4, char[48], uint8 x2
LOBBY_STRUCT = struct.Struct("<B B B B 48s B B")
# Breakdown:
# B x4 -> m_aiControlled, m_teamId, m_nationality, m_platform
# 48s -> m_name
# B x2 -> m_carNumber, m_readyStatus

# ============================
# Dataclasses
# ============================

@dataclass(slots=True)
class LobbyInfoData:
    aiControlled: int
    teamId: int
    nationality: int
    platform: int
    name: str
    carNumber: int
    readyStatus: int

@dataclass(slots=True)
class PacketLobbyInfoData:
    header: PacketHeader
    numPlayers: int
    lobbyPlayers: list[LobbyInfoData]

# ============================
# Parser
# ============================

def parse_lobby_info(data: bytes, header: PacketHeader, ctx: ParseContext) -> PacketLobbyInfoData:
    offset = header.STRUCT.size
    numPlayers = struct.unpack_from("<B", data, offset)[0] # Ignore ctx.numCars since this has its own player count
    offset += 1

    lobbyPlayers = []

    for _ in range(numPlayers):
        vals = LOBBY_STRUCT.unpack_from(data, offset)
        offset += LOBBY_STRUCT.size

        # Decode UTF-8 name, strip null bytes
        name = vals[4].decode("utf-8").rstrip("\x00")

        lobbyPlayers.append(LobbyInfoData(
            aiControlled=vals[0],
            teamId=vals[1],
            nationality=vals[2],
            platform=vals[3],
            name=name,
            carNumber=vals[5],
            readyStatus=vals[6]
        ))

    return PacketLobbyInfoData(
        header=header,
        numPlayers=numPlayers,
        lobbyPlayers=lobbyPlayers
    )
