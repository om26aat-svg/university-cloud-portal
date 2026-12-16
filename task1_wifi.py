
from mininet.log import setLogLevel, info
from mn_wifi.net import Mininet_wifi
from mn_wifi.node import OVSKernelAP
from mn_wifi.cli import CLI


def topology():

    net = Mininet_wifi(accessPoint=OVSKernelAP)

    info("*** Creating wireless stations\n")

    sta1 = net.addStation(
        'sta1',
        ip='192.168.1.10/24',
        mac='02:00:00:00:00:01',
        position='15,50,0',
        passwd='LabWifi2026!',
        encrypt='wpa2'
    )

    udp = net.addStation(
        'udp',
        ip='192.168.1.20/24',
        mac='02:00:00:00:00:02',
        position='65,50,0',
        passwd='LabWifi2026!',
        encrypt='wpa2'
    )

    info("*** Creating access points\n")

    ap1 = net.addAccessPoint(
        'ap1',
        ssid='Campus-WiFi',
        mac='02:00:00:00:00:11',
        mode='g',
        channel='1',
        position='20,50,0',
        model='DI524',
        range=25,
        encrypt='wpa2',
        passwd='LabWifi2026!',
        failMode='standalone'
    )

    ap2 = net.addAccessPoint(
        'ap2',
        ssid='Campus-WiFi',
        mac='02:00:00:00:00:12',
        mode='g',
        channel='6',
        position='60,50,0',
        model='DI524',
        range=25,
        encrypt='wpa2',
        passwd='LabWifi2026!',
        failMode='standalone'
    )

    info("*** Setting propagation model\n")
    net.setPropagationModel(model="logDistance", exp=4)

    info("*** Configuring wireless nodes\n")
    net.configureWifiNodes()

    info("*** Creating AP link\n")
    net.addLink(ap1, ap2)

    info("*** Displaying wireless topology\n")
    net.plotGraph(max_x=100, max_y=100)

    info("*** Starting network\n")
    net.build()

    ap1.start([])
    ap2.start([])

    try:
        info("*** Starting CLI\n")
        CLI(net)
    finally:
        net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    topology()

