import qrcode
ismlar = ["bexruz", "farrux", "opa"]

for ism in ismlar:
    rasm = qrcode.make(ism)
    rasm.save(ism + ".png")
    print(ism)