import streamlit as st
import qrcode
from io import BytesIO
import uuid
from PIL import Image
import base64

#--------------------
#OR GENERATION FUNCTION
#----------------------
def generate_qr(data):
    qr = qrcode.QRCode(version=1,box_size=10,border=4)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black",back_color="white")
    return img
#______________
#____________
st.set_page_config(page_title="Metro Ticket Booking")
st.title("MetroTicket Booking System with QR code + Auto Voice")
stations = ["ameerpet","miyapur","LB Nagar","KPHB","JNTU"]
name = st.text_input("passenger name")
source = st.selectbox("source Station", stations)
Destination = st.selectbox("Destination station",stations)
no_tickets = st.number_input("Number of Tickets",min_value=1, value=1)
price_per_ticket = 30
total_amount = no_tickets * price_per_ticket
st.info(f" Total Amount: {total_amount}")
#----------------------------

#---------------------
if st.button("Book Ticket"):
    if name.strip() == "":
        st.error("Please enter passenger name")
    elif source == Destination:
         st.source("source and destination cannot be same")
    else:
         booking_id = str(uuid.uuid4())
         
         #---------------------------
         #---------------------------
    qr_data = (
        f"BookingID: {booking_id}\n"
        f"Name: {name}\n"f"From: {source}\n"f"To:  {Destination}\n"f" Tickets:{no_tickets}"
            )
    qr_img = generate_qr(qr_data)
    
    buf = BytesIO()
    qr_img.save(buf, format="PNG")
    qr_bytes = buf.getvalue()

    st.success("Tickect Booked Successfully!")

    st.write("### Ticket Details")
    st.write(f"Booking ID:  {booking_id}")
    st.write(f"  passenger: {name}")
    st.write(f" From: {source}")
    st.write(f" To: {Destination}")
    st.write(f" From: {source}")
    st.write(f" Amount paid: {total_amount}")  
    st.image(qr_bytes, width=250)
                 
                        
              









