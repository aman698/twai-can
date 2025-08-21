#!/usr/bin/env python3
"""
Dummy CAN Sender Script for Testing ZLG USB-to-CAN Adapter
This script sends periodic CAN frames using python-can library
"""

import can
import time
import argparse

def create_dummy_sender(interface='can0', bitrate=500000, interval=1.0):
    """
    Create a dummy CAN sender that transmits test frames
    
    Args:
        interface: CAN interface name (default: can0)
        bitrate: CAN bus bitrate in bps (default: 500000)
        interval: Time between frames in seconds (default: 1.0)
    """
    try:
        # Configure CAN bus
        bus = can.interface.Bus(
            channel=interface,
            bustype='socketcan',
            bitrate=bitrate
        )
        
        print(f"Dummy CAN sender started on {interface}")
        print(f"Bitrate: {bitrate} bps")
        print(f"Interval: {interval} seconds")
        print("Press Ctrl+C to stop\n")
        
        frame_count = 0
        
        while True:
            # Create test frame
            msg = can.Message(
                arbitration_id=0x321,
                data=[0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08],
                is_extended_id=False
            )
            
            # Send frame
            bus.send(msg)
            frame_count += 1
            
            print(f"[{frame_count}] Sent: ID=0x{msg.arbitration_id:03X} "
                  f"Data={' '.join(f'{b:02X}' for b in msg.data)}")
            
            time.sleep(interval)
            
    except can.CanError as e:
        print(f"CAN Error: {e}")
    except KeyboardInterrupt:
        print("\nStopping dummy sender...")
    finally:
        bus.shutdown()
        print("CAN bus closed")

def main():
    parser = argparse.ArgumentParser(description='Dummy CAN Sender')
    parser.add_argument('-i', '--interface', default='can0',
                        help='CAN interface (default: can0)')
    parser.add_argument('-b', '--bitrate', type=int, default=500000,
                        help='CAN bitrate in bps (default: 500000)')
    parser.add_argument('-t', '--interval', type=float, default=1.0,
                        help='Frame interval in seconds (default: 1.0)')
    
    args = parser.parse_args()
    
    create_dummy_sender(
        interface=args.interface,
        bitrate=args.bitrate,
        interval=args.interval
    )

if __name__ == "__main__":
    main()
