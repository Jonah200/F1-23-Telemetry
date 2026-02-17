from packets.car_damage import parse_car_damage
from packets.car_motion import parse_motion
from packets.car_setup import parse_car_setup
from packets.car_status import parse_car_status
from packets.car_telemetry import parse_car_telemetry
from packets.event import parse_event
from packets.final_classification import parse_final_classification
from packets.header import parse_header
from packets.lap_data import parse_lap_data
from packets.lobby_info import parse_lobby_info
from packets.motion_ex import parse_motion_ex
from packets.participants import parse_participants
from packets.session_history import parse_session_history
from packets.session import parse_session
from packets.tyre_sets import parse_tyre_sets
from packets.ParseContext import ParseContext

PARSERS = {
    0: parse_motion,
    1: parse_session,
    2: parse_lap_data,
    3: parse_event,
    4: parse_participants,
    5: parse_car_setup,
    6: parse_car_telemetry,
    7: parse_car_status,
    8: parse_final_classification,
    9: parse_lobby_info,
    10: parse_car_damage,
    11: parse_session_history,
    12: parse_tyre_sets,
    13: parse_motion_ex
}



class PacketParser:
    def __init__(self):
        self.ctx = ParseContext()

    def parse(self, data):
        header = parse_header(data)
        parser = PARSERS.get(header.packetID)

        if not parser:
            raise ValueError(f"Unsupported Packet Type {header.packetID}")
        
        return parser(data, header, self.ctx)