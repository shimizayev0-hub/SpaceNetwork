import time
from traceback import print_tb

from space_network_lib import *


class Satellite(SpaceEntity):
    def receive_signal(self, packet: Packet):
        if isinstance(packet, RelayPacket):
            inner_packet = packet.data
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            attempt_transmission(inner_packet)
        else:
            print(f"Final destination reached: {packet.data}")

class BrokenConnectionError(Exception):
    pass

class Earth(SpaceEntity):
    def receive_signal(self, packet: Packet):
        if isinstance(packet, RelayPacket):
            inner_packet = packet.data
            print(f"Unwrapping and forwarding to {inner_packet.receiver}")
            attempt_transmission(inner_packet)
        else:
            print(f"Final destination reached: {packet.data}")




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
        except LinkTerminatedError:
            print("Link lost")
            raise BrokenConnectionError()
        except OutOfRangeError:
            print("Target out of range")
            raise BrokenConnectionError()


class RelayPacket(Packet):
    def __init__(self, packet_to_relay, sender, proxy):
        super().__init__(data = packet_to_relay, sender = sender, receiver = proxy)

    def __repr__(self):
        return f"RelayPacket(Relaying [{self.data}] to {self.receiver} from {self.sender})"

network = SpaceNetwork(level=3)
earth = Earth('earth', 0)
sat1 = Satellite('sat1',100)
sat2 = Satellite("sat2",200)
packet = Packet("hello world",sat1,sat2)

p_final = Packet("'hello from earth'", sat1, sat2)
p_earth_to_sat1 = RelayPacket(p_final, earth,sat1)
earth.receive_signal(p_earth_to_sat1)

if __name__ == "__mine__":
    try:
        attempt_transmission(packet)
    except BrokenConnectionError:
        print("Transmission failed")

