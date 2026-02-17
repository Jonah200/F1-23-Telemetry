import struct
from dataclasses import dataclass

HEADER_STRUCT = struct.Struct("<HBBBBBQfIIBB")

@dataclass(slots=True)
class PacketHeader:
    packetFormat: int
    gameYear: int
    gameMajorVersion: int
    gameMinorVersion: int
    packetVersion: int
    packetID: int
    sessionUID: float
    sessionTime: int
    frameIdentifier: int
    overallFrameIdentifier: int
    playerCarIndex: int
    secondaryPlayerCarIndex: int

def parse_header(data: bytes) -> PacketHeader:
    return PacketHeader(*HEADER_STRUCT.unpack_from(data, 0))

PacketHeader.STRUCT = HEADER_STRUCT