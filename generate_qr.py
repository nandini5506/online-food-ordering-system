import qrcode

# Website link
website_url = " http://10.50.204.14:8501"

# Generate QR code
qr = qrcode.make(website_url)

# Save QR image
qr.save("restaurant_qr.png")

print("QR Code generated successfully!")