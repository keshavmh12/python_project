import qrcode as qr
img = qr.make("https://github.com/keshavmh12")

img.save("my_github_profile.png")

