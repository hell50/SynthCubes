import argparse, smbus, sys, time

parser = argparse.ArgumentParser()

parser.add_argument('I2C_Address', metavar='Address', type=str, nargs='?', default='placeholder') #placeholder address
parser.add_argument('-d', '--delay', type=float, default='placeholder') #delay is seconds
parser.add_argument('-v', '--vref', type=float, default='placeholder') #voltage is V

args = parser.parse_args()

sleep_time = args.delay

i2c_address = int(args.I2C_Address, 16)

ADC_BITS = 10
MAX_ADC_COUNT = pow(2, ADC_BITS) - 1

VREF = args.vref
bus = smbus.SMbus(1) #uhh idk how this will work for esp32 i'll just search later