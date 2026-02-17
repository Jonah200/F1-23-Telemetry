import socket
import sys
import time
from collections import deque
import traceback

import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtWidgets

from parser import PacketParser

# ======================
# UDP Setup
# ======================

UDP_IP = "0.0.0.0"
UDP_PORT = 20777

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))
sock.setblocking(False)

print("Listening for telemetry...")


# ======================
# Qt App Setup
# ======================

app = QtWidgets.QApplication(sys.argv)

win = pg.GraphicsLayoutWidget(title="Live Speed Telemetry")
win.resize(900, 500)
win.show()

plot = win.addPlot(title="Speed vs Time")
plot.setLabel('left', 'Speed', units='km/h')
plot.setLabel('bottom', 'Time', units='s')
plot.showGrid(x=True, y=True)

curve = plot.plot(pen='y')


# ======================
# Data Buffers
# ======================

MAX_POINTS = 500
time_data = deque(maxlen=MAX_POINTS)
speed_data = deque(maxlen=MAX_POINTS)

start_time = time.time()
packet_parser = PacketParser()

# ======================
# Update Loop
# ======================

def update():
    try:
        while True:
            data, _ = sock.recvfrom(2048)
            packet = packet_parser.parse(data)
            assert hasattr(packet, "header")
            match packet.header.packetID:
                case 0: # Motion  Packet
                    pass
                case 1: # Session Packet
                    pass
                case 2: # Lap Data Packet
                    pass
                case 3: # Event Packet
                    pass
                case 4: # Participants Packet
                    pass
                case 5: # Car Setup Packet
                    pass
                case 6: # Car Telemetry Packet
                    player_idx = packet.header.playerCarIndex
                    car = packet.cars[player_idx]
                    t = time.time() - start_time
                    time_data.append(t)
                    speed_data.append(car.speed)
                case 7: # Car Status Packet
                    pass
                case 8: # Final Classification Packet
                    pass
                case 9: # Lobby Info Packet
                    pass
                case 10: # Car Damage Packet
                    pass
                case 11: # Session History Packet
                    pass
                case 12: # Tyre Sets Packet
                    pass
                case 13: # Motion Ex Packet
                    pass
                case _:
                    pass
    
    except BlockingIOError:
        pass
    except IndexError as e:
        last = traceback.extract_tb(e.__traceback__)[-1]
        print(f"Error in {last.name} on line {last.line}")
    except ValueError as e:
        print(f"Encountered an error: {e}")

    if time_data:
        curve.setData(time_data, speed_data)


timer = QtCore.QTimer()
timer.timeout.connect(update)
timer.start(16)   # ~60 FPS


# ======================
# Run
# ======================

sys.exit(app.exec())