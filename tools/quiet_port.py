#!/usr/bin/env python3
"""Open the receiver's USB console with DTR and RTS low, without a reset on the way.

C5VRX by Twotoz and the C5VRX contributors. The tools open the port with DTR
and RTS low so that no line reset reaches a running receiver (a reset hangs it
in ROM until power is removed, issue #298). On POSIX that is not enough: the
kernel raises both lines when the port is opened and pyserial then drops DTR
before RTS, so the port passes through DTR=0/RTS=1, which is the
USB-Serial-JTAG reset. Seen on macOS 27 with pyserial 3.5: every open reset
the chip (rst:0x15 USB_UART_HPSYS on a stock image, a silent hung board on
C5VRX-5). Here RTS is dropped first and DTR after the open, so the lines go
1/1 -> 1/0 -> 0/0. Windows keeps the old order: it is not known to reset
there.
"""
import os


def open_low(s):
    """Open the configured, still closed pyserial port s; DTR and RTS end low."""
    if os.name == "nt":
        s.dtr = False
        s.rts = False
        s.open()
        return s
    s.dtr = True
    s.rts = False
    s.open()
    s.dtr = False
    return s
