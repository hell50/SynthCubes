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

t = 0 #sets time to 0 to intialize, will eventually set up IRQ instead

while True:
    rd = bus.read_word_data(i2c_address, 0)

    # "Exchange high and low bytes" - need to research more
    data = ((rd & 0xFF) << 8) | ((rd & 0xFF00) >> 8)
    # "Ignores two least significant bits" - I think I get this one but I need to do more research
    data = data >> 2
    # Breaking down line 66: 
