# This program was modified by ThankGod Hunyinbo / n01754713



import socket
import argparse
import struct
import os

CHUNK_SIZE = 1024
TIMEOUT = 0.5

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--target_port', type=int, required=True)
    parser.add_argument('--file', type=str, required=True)
    args = parser.parse_args()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(TIMEOUT)

    server_address = ('localhost', args.target_port)

    seq_num = 0

    with open(args.file, 'rb') as f:
        while True:
            data = f.read(CHUNK_SIZE)
            if not data:
                break

            packet = struct.pack('!I', seq_num) + data

            while True:
                sock.sendto(packet, server_address)

                try:
                    ack_packet, _ = sock.recvfrom(4)
                    ack_seq = struct.unpack('!I', ack_packet)[0]

                    if ack_seq == seq_num:
                        break  # Correct ACK received
                except socket.timeout:
                    continue  # Retransmit

            seq_num += 1

    # Send termination packet
    sock.sendto(struct.pack('!I', 99999999), server_address)
    sock.close()

if __name__ == "__main__":
    main()
