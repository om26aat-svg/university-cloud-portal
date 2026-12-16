from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI

def topology():
    net = Mininet_wifi(accessPoint=OVSKernelAP)

    info("*** Creating wireless stations\n")
    sta1 = net.addStation(
        'sta1', ip='192.168.1.10/24',
        position='15,50,0')

    udp = net.addStation(
        'udp', ip='192.168.1.20/24',
        position='65,50,0')

    info("*** Creating access points\n")
    ap1 = net.addAccessPoint(
        'ap1', ssid='AP1-WiFi',
        mode='g', channel='1',
        position='20,50,0',
        range=25, failMode='standalone')

    ap2 = net.addAccessPoint(
        'ap2', ssid='AP2-WiFi',
        mode='g', channel='6',
        position='60,50,0',
        range=25, failMode='standalone')

    net.configureWifiNodes()

    info("*** Creating AP link\n")
    net.addLink(ap1, ap2)

    net.plotGraph(max_x=100, max_y=100)

    info("*** Starting network\n")
    net.build()
    ap1.start([])
    ap2.start([])

    try:
        CLI(net)
    finally:
        net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    topology()
