import streamlit as st

def render_booking_card(booking: dict):
    st.markdown(f"""
    <div class="booking-card">
        <h3 style="margin: 0; display: flex; justify-content: space-between;">
            <span>🎟️ Reservation {booking.get('status', '').title()}</span>
            <span style="font-size: 0.8em; opacity: 0.8;">{booking.get('id', '')}</span>
        </h3>
        <hr style="border-color: rgba(255,255,255,0.2); margin: 12px 0;">
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px;">
            <div>
                <p style="margin: 0; font-size: 0.8em; opacity: 0.8;">Date</p>
                <p style="margin: 0; font-weight: bold;">{booking.get('date')}</p>
            </div>
            <div>
                <p style="margin: 0; font-size: 0.8em; opacity: 0.8;">Time</p>
                <p style="margin: 0; font-weight: bold;">{booking.get('time')}</p>
            </div>
            <div>
                <p style="margin: 0; font-size: 0.8em; opacity: 0.8;">Party Size</p>
                <p style="margin: 0; font-weight: bold;">{booking.get('party_size')} ppl</p>
            </div>
            <div>
                <p style="margin: 0; font-size: 0.8em; opacity: 0.8;">Name</p>
                <p style="margin: 0; font-weight: bold;">{booking.get('customer_name')}</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
