# Socket Programming Guide

This project relies heavily on the built-in Python `socket` module. This guide explains the core concepts used in the code.

## What is a Socket?
A socket is an endpoint for sending and receiving data across a network. It combines an IP address and a Port number.
In Python, we create a TCP socket using:
```python
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
```
- `AF_INET`: Address Family IPv4.
- `SOCK_STREAM`: Connection-oriented TCP protocol. For UDP, we would use `SOCK_DGRAM`.

## The TCP Handshake
When our `ports.py` script checks if a port is open, it initiates a TCP 3-way handshake:
1. **SYN**: The scanner sends a synchronize packet to the target port.
2. **SYN-ACK**: If the port is open and listening, the target replies with synchronize-acknowledge.
3. **ACK**: The scanner replies with an acknowledge packet, establishing the connection.

If the port is closed, the target responds with an **RST** (Reset) packet.
If the port is filtered (e.g., blocked by a firewall), the packet is dropped, and our socket times out.

## `connect` vs `connect_ex`
In standard socket programming:
- `s.connect((ip, port))` raises an exception if the connection fails. This requires a `try...except` block.
- `s.connect_ex((ip, port))` returns an error indicator (an integer). `0` means success (open port), while error codes like `11` or `10060` (Windows) indicate timeouts (filtered ports), and `111` or `10061` indicate connection refused (closed ports).

Our scanner uses `connect_ex` for cleaner flow control when scanning thousands of ports.

## Multithreading with `ThreadPoolExecutor`
Network operations are I/O bound. If we scan 1000 ports sequentially with a 1-second timeout, a firewall-filtered host will take 1000 seconds to scan!

By using `concurrent.futures.ThreadPoolExecutor`, we spawn multiple threads (e.g., 100 at a time). While one thread is waiting for a socket timeout, another thread can actively initiate a connection on a different port. This reduces a 1000-second scan to roughly 10 seconds.
