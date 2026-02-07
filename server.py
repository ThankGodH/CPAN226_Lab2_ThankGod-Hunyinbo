# This program was modified by ThankGod Hunyinbo - n01754713



import socket
import argparse
import struct

CHUNK_SIZE = 1024

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--port', type=int, required=True)
    parser.add_argument('--output', type=str, required=True)
    args = parser.parse_args()

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(('localhost', args.port))

    expected_seq = 0
    buffer = {}

    with open(args.output, 'wb') as f:
        while True:
            packet, client_address = sock.recvfrom(CHUNK_SIZE + 4)

            seq_num = struct.unpack('!I', packet[:4])[0]

            # Termination condition
            if seq_num == 99999999:
                break

            data = packet[4:]

            # Send ACK
            ack_packet = struct.pack('!I', seq_num)
            sock.sendto(ack_packet, client_address)

            if seq_num == expected_seq:
                f.write(data)
                expected_seq += 1

                # Check buffer
                while expected_seq in buffer:
                    f.write(buffer.pop(expected_seq))
                    expected_seq += 1

            elif seq_num > expected_seq:
                buffer[seq_num] = data

            # else: duplicate → ignore

    sock.close()

if __name__ == "__main__":
    main()
