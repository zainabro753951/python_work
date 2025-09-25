import qrcode
import time


def make_qrcode(
    data,
    box_size=10,
    border=5,
    qr_fill_color="black",
    qr_back_color="white",
    image_name=None,
    version=1,
):
    # Current Time for file naming
    current_time = time.ctime().split(" ")
    file_time = "_".join(current_time).replace(":", "-")
    file_name = f"{file_time}.png"

    qr = qrcode.QRCode(
        version=version,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=qr_fill_color, back_color=qr_back_color)
    img.save(image_name if image_name else file_name)
    print("QR Code successfully generated. Check your current directory!")


make_qrcode(data="Hello How are you what is your name")
