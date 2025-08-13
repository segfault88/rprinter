from escpos import printer

# 0416:5011
# bEndpointAddress     0x81  EP 1 IN
# bEndpointAddress     0x01  EP 1 OUT


def main():
    p = printer.Usb(0x0416, 0x5011)
    p.text("Hello from rprinter!\n")
    p.qr("WIFI:T:WPA;S:ssid;P:this is not the password;;", center=True, size=16)
    p.cut()


if __name__ == "__main__":
    main()
