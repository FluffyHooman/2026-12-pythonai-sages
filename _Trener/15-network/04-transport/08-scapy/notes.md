---
url: https://python3.info/network/transport/scapy.html
---

# Transport ``scapy``

```pycon



```

## Installation

```pycon



```

## Running

```pycon



```

## Basic usage

```pycon



```

## Displays all available protocols

```pycon



```

## Lists all command functions

```pycon



```

## Reading PCAP files
* Read packets from a *pcap* file
* Write packets to a *pcap* file.

```pycon



```

## Graphical dumps (PDF, PS)

```pycon



```

## Generating sets of packets

```pycon



```

## List of possible fields

```pycon



```

## IP packages
* Packets are constructed as layers of protocols, loosely analogous to the *OSI* model, which can be manipulated independently or glued together.
* `IP()` object represents an *IPv4* header.

```pycon



```

## Create package

```pycon



```

## Modify package

```pycon



```

## Show package

```pycon



```

## TCP Package

```pycon



```

## Add TCP layer to IP package
* Add a layer for protocol by using the division operator

```pycon



```

## Ethernet frames

```pycon



```

## Sending packets

```pycon



```

## OSI layer three
* `send()` function if transmitting at layer three (i.e. without a layer two header)

```pycon



```

## OSI layer two
* `sendp()` function if transmitting at layer two
* Values for blank fields, such as the source and destination addresses in the Ethernet header, are populated automatically by `scapy` where possible.

```pycon



```

## Send and Receive
* `scapy` has the ability to listen for responses to packets it sends, such as *ICMP* echo requests (pings).

```pycon



```

## One packet
* Build an *IP* packet carrying an *ICMP* header
* Use the `sr()` (send/receive) function to transmit the packet and record any response

```pycon



```

## Many packets
* Send and listen for responses to multiple copies of the same packet
* Use the `srloop()` function and specify a count of packets to send

```pycon



```

## SYN Scans
* `SA` or `SYN-ACK` flags indicating an open port.

```pycon



```

## Scan one port

```pycon



```

## Scan port range

```pycon



```

## Advanced examples
* https://scapy.readthedocs.io/en/latest/usage.html

```pycon



```

