#!/usr/bin/env python3

from mininet.net import Mininet
from mininet.node import OVSSwitch
from mininet.cli import CLI
from mininet.log import setLogLevel, info


def cloudNetwork():

    net = Mininet(
        controller=None,
        switch=OVSSwitch,
        ipBase='10.0.0.0/24'
    )

    info('*** Creating two hosts\n')

    h1 = net.addHost('h1', ip='10.0.0.1/24')
    h2 = net.addHost('h2', ip='10.0.0.2/24')

    info('*** Creating three switches\n')

    s1 = net.addSwitch('s1', failMode='standalone')
    s2 = net.addSwitch('s2', failMode='standalone')
    s3 = net.addSwitch('s3', failMode='standalone')

    info('*** Establishing network links\n')

    net.addLink(h1, s1)
    net.addLink(h2, s1)
    net.addLink(s1, s2)
    net.addLink(s2, s3)

    info('*** Configuring Internet NAT gateway\n')

    nat = net.addNAT(
        name='nat0',
        connect=s3,
        ip='10.0.0.254/24'
    )

    try:
        net.start()
        nat.configDefault()

        h1.setDefaultRoute('via 10.0.0.254')
        h2.setDefaultRoute('via 10.0.0.254')

        info('*** Cloud website URL\n')
        info('https://university-cloud-portal.onrender.com/\n')

        info('*** Network ready for testing\n')

        CLI(net)

    finally:
        net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    cloudNetwork()
