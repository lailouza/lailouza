# Usage: python3 make_qr.py https://YOUR-SITE-ADDRESS/   (needs: pip install qrcode pillow)
# Writes qr/a.png ... qr/h.png (print-size 900x900). Scene x opens at <address>/x/
import sys,qrcode
base=sys.argv[1].rstrip("/")+"/"
for k in "abcdefgh":
    q=qrcode.QRCode(border=2,box_size=20,error_correction=qrcode.constants.ERROR_CORRECT_M);q.add_data(base+k+"/");q.make()
    q.make_image().convert("RGB").resize((900,900)).save(f"qr/{k}.png");print(k,base+k+"/")
