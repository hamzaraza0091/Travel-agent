import streamlit as st
from graph import build_parallel_graph
from memory.store import update_memory, load_memory

# Page config
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌴",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .success-box {
        background-color: #E8F5E9;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #4CAF50;
    }
    .warning-box {
        background-color: #FFF3E0;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #FF9800;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🌴 Multi-Agent AI Travel Planner</h1>', 
            unsafe_allow_html=True)

# ─────────────────────────────────────
# SIDEBAR - Memory
# ─────────────────────────────────────
with st.sidebar:
    st.header("🧠 User Memory")
    mem = load_memory()
    st.write(f"**Favorite Destinations:** {mem.get('favorite_destinations', [])}")
    st.write(f"**Trips Planned:** {len(mem.get('travel_history', []))}")
    st.write(f"**Budget Style:** {mem.get('budget_style', 'budget')}")

# ─────────────────────────────────────
# USER INPUT FORM
# ─────────────────────────────────────
col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("📍 Trip Details")
    destination = st.text_input("Destination", value="Dubai", placeholder="e.g., Dubai")
    travel_dates = st.text_input("Travel Dates", value="10 August – 15 August")
    budget = st.number_input("Budget (USD)", min_value=100, value=1500, step=50)
    travelers = st.number_input("Travelers", min_value=1, value=2, step=1)

with col2:
    st.subheader("⭐ Preferences")
    interests = st.multiselect(
        "Interests",
        ["Beaches", "Shopping", "Food", "Adventure Activities", "Culture"],
        default=["Beaches", "Shopping", "Food"]
    )
    requirements = st.multiselect(
        "Requirements",
        ["Budget-friendly", "Family-friendly"],
        default=["Budget-friendly"]
    )

# ─────────────────────────────────────
# GENERATE BUTTON
# ─────────────────────────────────────
if st.button("🚀 Generate Travel Plan", type="primary", use_container_width=True):
    
    if not destination:
        st.error("❌ Please enter a destination!")
    else:
        with st.spinner("🤖 Multi-Agent system working..."):
            
            # Build and run graph
            app = build_parallel_graph()
            
            initial_state = {
                "destination": destination,
                "travel_dates": travel_dates,
                "budget": float(budget),
                "travelers": int(travelers),
                "interests": [i.lower() for i in interests],
                "requirements": requirements
            }
            
            result = app.invoke(initial_state)
        
        # ─────────────────────────────────────
        # DISPLAY RESULTS
        # ─────────────────────────────────────
        st.success("✅ Travel plan generated!")
        
        # Budget Status
        budget_res = result.get("budget_result", {})
        status = budget_res.get("status", "ok")
        
        if status == "ok":
            st.markdown("""
            <div class="success-box">
                <h3>✅ Within Budget!</h3>
                <p>You have ${:.2f} remaining</p>
            </div>
            """.format(budget_res.get("remaining_budget", 0)), unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="warning-box">
                <h3>⚠️ Over Budget</h3>
                <p>Consider cheaper options</p>
            </div>
            """, unsafe_allow_html=True)
        
        # Budget Summary
        col_a, col_b, col_c = st.columns(3)
        with col_a:
            st.metric("Total Cost", f"${budget_res.get('total_cost', 0):.2f}")
        with col_b:
           st.metric(
    "Budget",
    f"${budget_res.get('budget', 0):.2f}"
)
        with col_c:
            st.metric("Remaining", f"${budget_res.get('remaining_budget', 0):.2f}")
        
        st.divider()
        
        # ─────────────────────────────────────
        # EXPANDABLE SECTIONS
        # ─────────────────────────────────────
        
        with st.expander("✈️ Flight Information", expanded=True):
            flight = result.get("flight_info", {})
            st.write(f"**Airline:** {flight.get('airline', 'N/A')}")
            st.write(f"**Departure:** {flight.get('departure', 'N/A')}")
            st.write(f"**Return:** {flight.get('return_date', 'N/A')}")
            st.write(f"**Price/Person:** ${flight.get('price_per_person', 0)}")
            st.write(f"**Total:** ${flight.get('total_flights', 0)}")
        
        with st.expander("🏨 Hotel Information", expanded=True):
            hotel = result.get("hotel_info", {})
            st.write(f"**Hotel:** {hotel.get('hotel', 'N/A')}")
            st.write(f"**Area:** {hotel.get('area', 'N/A')}")
            st.write(f"**Rating:** {hotel.get('rating', 'N/A')} ⭐")
            st.write(f"**Price/Night:** ${hotel.get('price_per_night', 0)}")
            st.write(f"**Total ({hotel.get('nights', 0)} nights):** ${hotel.get('total_cost', 0)}")
        
        with st.expander("🎢 Attractions"):
            for i, attr in enumerate(result.get("attractions", {}).get("attractions", []), 1):
                st.write(f"{i}. {attr}")
        
        with st.expander("🌤️ Weather"):
            weather = result.get("weather_info", {})
            st.write(f"**Temperature:** {weather.get('temperature', 'N/A')}")
            st.write(f"**Condition:** {weather.get('condition', 'N/A')}")
            st.write("**Tips:**")
            for tip in weather.get("tips", []):
                st.write(f"   {tip}")
        
        with st.expander("📋 Visa Requirements"):
            visa = result.get("visa_info", {})
            st.write(f"**Required:** {'Yes' if visa.get('visa_required') else 'No'}")
            st.write(f"**Type:** {visa.get('type', 'N/A')}")
            st.write(f"**Processing:** {visa.get('processing_time', 'N/A')}")
            st.write(f"**Cost:** {visa.get('cost', 'N/A')}")
            st.write("**Documents:**")
            for doc in visa.get("documents", []):
                st.write(f"   • {doc}")
        
        # ─────────────────────────────────────
        # FINAL ITINERARY
        # ─────────────────────────────────────
        st.divider()
        st.subheader("📅 Complete Itinerary")
        
        itinerary_data = result.get("itinerary", {})
        itinerary_text = itinerary_data.get("itinerary", "No itinerary generated")
        
        st.text(itinerary_text)
        
        # ─────────────────────────────────────
        # SAVE & DOWNLOAD
        # ─────────────────────────────────────
        update_memory(destination, interests, budget)
        st.info("💾 Trip saved to memory!")
        
        st.download_button(
            label="📥 Download Itinerary",
            data=itinerary_text,
            file_name=f"trip_{destination.replace(' ', '_')}.txt",
            mime="text/plain"
        )