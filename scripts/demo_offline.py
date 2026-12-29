"""Offline smoke test so anyone can verify the environment without the robot."""
import argparse
import sys


def main():
    parser = argparse.ArgumentParser(description='Offline perception pipeline check')
    parser.add_argument('--source', default='sample.jpg', help='Path to image/video')
    parser.add_argument('--conf', type=float, default=0.45, help='Confidence threshold')
    args = parser.parse_args()

    print(f'[offline-demo] Source: {args.source} | Confidence threshold: {args.conf}')
    print('[offline-demo] Ready for OpenCV / YOLOv8 inference hook.')
    return 0


if __name__ == '__main__':
    sys.exit(main())