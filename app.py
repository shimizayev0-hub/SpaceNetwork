import time
from traceback import print_tb

from space_network_lib import *


class Satellite(SpaceEntity):
    def receive_signal(self, packet: Packet):
        print(f"[{self.name}] Received: {packet}")


network = SpaceNetwork(level=2)
sat1 = Satellite('sat1',100)
sat2 = Satellite("sat2",200)
packet = Packet("hello world",sat1,sat2)

def attempt_transmission(packet):
    while True:
        try:
            network.send(packet)
            break
        except TemporalInterferenceError:
            print(',Interference ,waiting...')
            time.sleep(2)
        except DataCorruptedError:
            print('Data corrupted, retrying...')



attempt_transmission(packet)