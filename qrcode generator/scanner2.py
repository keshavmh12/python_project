import qrcode
from qrcode.constants import ERROR_CORRECT_H

qr = qrcode.QRCode(
    version=1,
    error_correction=ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data("https://www.instagram.com/keshavmh12/")
qr.make(fit=True)                         # generate the matrix
img = qr.make_image(fill_color="red", back_color="white")
img.save("myinstaid.png")
print("Saved myinstaid.png")
