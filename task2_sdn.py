from mininet.net import Mininet
from mininet.node import RemoteController, OVSSwitch
from mininet.link import TCLink
from mininet.cli import CLI
from mininet.log import setLogLevel, info


def topology():

    net = Mininet(
        controller=None,
        switch=OVSSwitch,
        link=TCLink,
        autoSetMacs=True
    )

    info("*** Adding ONOS controller\n")

    net.addController(
        'c0',
        controller=RemoteController,
        ip='127.0.0.1',
        port=6653
    )

    info("*** Creating seven OpenFlow switches\n")

    switches = []

    for i in range(1, 8):
        switch = net.addSwitch(
            's' + str(i),
            protocols='OpenFlow13',
            failMode='secure',
            dpid=format(i, '016x')
        )
        switches.append(switch)

    info("*** Creating six lecture room hosts\n")

    for i in range(1, 7):

        host = net.addHost(
            'h' + str(i),
            ip='172.16.1.' + str(i) + '/16',
            mac='02:00:00:00:00:' + format(i, '02x')
        )

        net.addLink(host, switches[i - 1])

    info("*** Creating two servers\n")

    server1 = net.addHost(
        'server1',
        ip='172.16.1.101/16',
        mac='02:00:00:00:00:65'
    )

    server2 = net.addHost(
        'server2',
        ip='172.16.1.102/16',
        mac='02:00:00:00:00:66'
    )

    net.addLink(server1, switches[6])
    net.addLink(server2, switches[6])

    info("*** Creating ring topology\n")

    for i in range(7):
        net.addLink(
            switches[i],
            switches[(i + 1) % 7]
        )

    info("*** Starting SDN network\n")

    try:
        net.start()
        net.waitConnected(timeout=30)
        CLI(net)
    finally:
        net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()
