from space_network_lib import *


class Satellite(SpaceEntity):
    def receive_signal(self, packet: Packet):
        print(f"[{self.name}] Received: {packet}")


network = SpaceNetwork(level=1)
sat1 = Satellite('sat1',100)
sat2 = Satellite("sat2",200)
packet = Packet("hello world",sat1,sat2)

network.send(packet)