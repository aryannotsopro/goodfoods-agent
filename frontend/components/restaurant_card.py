import streamlit as st

def render_restaurant_card(restaurant: dict):
    st.markdown(f"""
    <div class="restaurant-card">
        <div style="display: flex; justify-content: space-between; align-items: baseline;">
            <h3 style="margin: 0;">{restaurant.get('name', 'Unknown')}</h3>
            <span style="background: #fbbf24; color: #78350f; padding: 2px 8px; border-radius: 12px; font-weight: bold; font-size: 0.8em;">★ {restaurant.get('rating', 'N/A')}</span>
        </div>
        <p style="color: gray; margin-top: 4px; margin-bottom: 12px;">{restaurant.get('cuisine_type')} • {restaurant.get('price_range')} • {restaurant.get('address')}</p>
        <p>{restaurant.get('description')}</p>
        <div style="display: flex; gap: 8px; flex-wrap: wrap;">
    """, unsafe_allow_html=True)
    
    opts = restaurant.get('dietary_options', {})
    for k, v in opts.items():
        if v:
            st.markdown(f'<span style="background: rgba(16, 185, 129, 0.1); color: #059669; padding: 2px 8px; border-radius: 6px; font-size: 0.8em;">{k.replace("_", " ").title()}</span>', unsafe_allow_html=True)
            
    st.markdown("</div></div>", unsafe_allow_html=True)
