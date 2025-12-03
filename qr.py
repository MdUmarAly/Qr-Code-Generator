import qrcode

# taking UPI id as input

upi_id  = input("Enter your UPI ID: ")

# generating QR code

phonpe_url = f"upi://pay?pa={upi_id}&pn=recipient%20name&mc=1234"
paytm_url = f"upi://pay?pa={upi_id}&pn=recipient%20name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_id}&pn=recipient%20name&mc=1234"

qr_phonpe = qrcode.make(phonpe_url)
qr_paytm = qrcode.make(paytm_url)
qr_google_pay = qrcode.make(google_pay_url)
 
# saving QR code as image

qr_phonpe.save("phonpe_qr.png")
qr_paytm.save("paytm_qr.png")
qr_google_pay.save("google_pay_qr.png")

print("QR codes generated and saved as phonpe_qr.png, paytm_qr.png, and google_pay_qr.png")

# Displaying the QR codes
qr_phonpe.show()
qr_paytm.show()
qr_google_pay.show()

