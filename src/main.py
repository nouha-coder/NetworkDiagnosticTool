
import streamlit as st

from device_scanner import load_devices, add_device, remove_device
from ping_test import ping_device
from port_test import scan_common_ports
from network_info import get_network_info
from dns_test import resolve_domain, reverse_dns_lookup
from report_generator import generate_pdf_report


st.set_page_config(
    page_title="Network Diagnostic Tool",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.markdown("""
<style>
    .stApp {
        background: #101318;
        color: #E8EDF5;
    }

    .block-container {
        max-width: 1500px;
        padding-top: 1.5rem;
        padding-bottom: 3rem;
    }

    [data-testid="stSidebar"] {
        background: #171C24;
        border-right: 1px solid #2B3440;
    }

    [data-testid="stSidebar"] * {
        color: #E8EDF5;
    }

    [data-testid="stSidebar"] div.stButton > button {
        background: transparent;
        color: #C5CEDA;
        border: none;
        text-align: left;
        justify-content: flex-start;
        padding: 10px 14px;
        font-weight: 500;
        border-radius: 8px;
        min-height: 40px;
    }

    [data-testid="stSidebar"] div.stButton > button:hover {
        background: #26354D;
        color: #FFFFFF;
        border: none;
    }

    .brand {
        font-size: 21px;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.5px;
    }

    .brand-sub {
        color: #8D9AA9;
        font-size: 10px;
        letter-spacing: 1.2px;
        margin-top: 5px;
    }

    .top-label {
        color: #32E68A;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-bottom: 5px;
    }

    .main-title {
        font-size: 29px;
        font-weight: 800;
        color: #FFFFFF;
        letter-spacing: -0.8px;
        margin-bottom: 2px;
    }

    .main-subtitle {
        font-size: 13px;
        color: #8491A2;
        margin-bottom: 23px;
    }

    .section-title {
        font-size: 16px;
        color: #F2F5FA;
        font-weight: 750;
        margin-top: 12px;
        margin-bottom: 13px;
    }

    .metric-card {
        background: linear-gradient(145deg, #202833, #191F28);
        border: 1px solid #34404D;
        border-radius: 12px;
        padding: 17px;
        min-height: 105px;
        box-shadow: 0 4px 18px rgba(0,0,0,0.16);
    }

    .metric-label {
        color: #A5B1C0;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.8px;
    }

    .metric-value {
        color: #FFFFFF;
        font-size: 27px;
        font-weight: 800;
        margin-top: 8px;
        line-height: 1.2;
    }

    .metric-green {
        color: #35E68B;
    }

    .metric-cyan {
        color: #39DDF5;
    }

    .metric-purple {
        color: #C18AFF;
    }

    .metric-sub {
        color: #8491A2;
        font-size: 10px;
        margin-top: 5px;
    }

    .info-card {
        background: #1B222C;
        border: 1px solid #303B49;
        border-radius: 11px;
        padding: 16px;
        min-height: 88px;
    }

    .info-label {
        color: #8491A2;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .info-value {
        color: #F4F7FB;
        font-size: 16px;
        font-weight: 750;
        margin-top: 7px;
        overflow-wrap: anywhere;
    }

    div[data-testid="stMetric"] {
        background: #202833;
        border: 1px solid #34404D;
        border-radius: 11px;
        padding: 14px;
    }

    div[data-testid="stMetricLabel"] {
        color: #A5B1C0;
    }

    div[data-testid="stMetricValue"] {
        color: #FFFFFF;
    }

    div[data-testid="stExpander"] {
        background: #1B222C;
        border: 1px solid #303B49;
        border-radius: 10px;
    }

    div[data-testid="stDataFrame"] {
        border: 1px solid #303B49;
        border-radius: 9px;
        overflow: hidden;
    }

    div.stButton > button,
    div.stFormSubmitButton > button,
    div[data-testid="stDownloadButton"] button {
        background: #246BFD;
        color: white;
        border: 1px solid #246BFD;
        border-radius: 8px;
        font-weight: 700;
        min-height: 39px;
    }

    div.stButton > button:hover,
    div.stFormSubmitButton > button:hover,
    div[data-testid="stDownloadButton"] button:hover {
        background: #1855D1;
        color: white;
        border-color: #1855D1;
    }

    input, textarea {
        background: #202833 !important;
        color: white !important;
    }

    [data-baseweb="select"] > div {
        background: #202833;
        border-color: #34404D;
    }

    .stTextInput label,
    .stSelectbox label {
        color: #B8C3D1 !important;
    }

    hr {
        border-color: #303B49;
    }

    .footer {
        text-align: center;
        color: #647386;
        font-size: 11px;
        padding-top: 15px;
    }
</style>
""", unsafe_allow_html=True)


# NETWORK INFORMATION

network_info = get_network_info()
devices = load_devices()

results = []

if devices:
    with st.spinner("Scanning registered computers..."):
        for device in devices:
            result = ping_device(device["ip"])
            result["name"] = device["name"]
            result["ports"] = scan_common_ports(device["ip"])
            result["dns"] = reverse_dns_lookup(device["ip"])
            results.append(result)


online = sum(
    1 for result in results
    if result["status"] == "Online"
)

no_response = len(results) - online

latencies = [
    result["average_latency"]
    for result in results
    if result["average_latency"] is not None
]

average_latency = (
    sum(latencies) / len(latencies)
    if latencies else None
)

packet_losses = [
    result["packet_loss"]
    for result in results
]

average_loss = (
    sum(packet_losses) / len(packet_losses)
    if packet_losses else None
)


# SIDEBAR

with st.sidebar:

    st.markdown(
        '<div class="brand">🌐 Network Diagnostic Tool</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-sub">NETWORK MONITORING SYSTEM</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("MAIN MENU")

    if "page" not in st.session_state:
        st.session_state.page = "Dashboard"

    if st.button("Dashboard", use_container_width=True):
        st.session_state.page = "Dashboard"

    if st.button("Computers", use_container_width=True):
        st.session_state.page = "Computers"

    if st.button("Diagnostics", use_container_width=True):
        st.session_state.page = "Diagnostics"

    if st.button("DNS Test", use_container_width=True):
        st.session_state.page = "DNS Test"

    if st.button("Reports", use_container_width=True):
        st.session_state.page = "Reports"

    page = st.session_state.page

    st.divider()

    st.caption("LOCAL MACHINE")
    st.write(network_info["hostname"])
    st.caption(network_info["local_ip"])

    st.divider()

    st.caption("PYTHON · STREAMLIT")


# HEADER

st.markdown(
    '<div class="top-label">NETWORK MONITORING SYSTEM</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-title">Network Diagnostic Tool</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-subtitle">'
    'Advanced local network diagnostics and monitoring'
    '</div>',
    unsafe_allow_html=True
)


# DASHBOARD

if page == "Dashboard":

    st.markdown(
        '<div class="section-title">NETWORK STATUS OVERVIEW</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">ONLINE STATUS</div>
                <div class="metric-value metric-green">{online}</div>
                <div class="metric-sub">Connected computers</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        latency_text = (
            f"{average_latency:.2f} ms"
            if average_latency is not None else "N/A"
        )

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">AVERAGE LATENCY</div>
                <div class="metric-value metric-cyan">{latency_text}</div>
                <div class="metric-sub">Ping response time</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">TOTAL COMPUTERS</div>
                <div class="metric-value">{len(devices)}</div>
                <div class="metric-sub">Registered devices</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        loss_text = (
            f"{average_loss:.1f}%"
            if average_loss is not None else "N/A"
        )

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">PACKET LOSS</div>
                <div class="metric-value metric-purple">{loss_text}</div>
                <div class="metric-sub">Average packet loss</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-title">LOCAL NETWORK INFORMATION</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-label">HOSTNAME</div>
                <div class="info-value">{network_info["hostname"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-label">LOCAL IP ADDRESS</div>
                <div class="info-value">{network_info["local_ip"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-label">DEFAULT GATEWAY</div>
                <div class="info-value">{network_info["gateway"]}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-title">COMPUTER MONITORING</div>',
        unsafe_allow_html=True
    )

    if results:

        for result in results:

            with st.expander(
                f"{result['name']}  ·  {result['ip']}  ·  {result['status']}",
                expanded=True
            ):

                col1, col2, col3 = st.columns(3)

                col1.metric("Status", result["status"])

                latency = result["average_latency"]

                col2.metric(
                    "Latency",
                    f"{latency:.2f} ms"
                    if latency is not None else "N/A"
                )

                col3.metric(
                    "Packet Loss",
                    f"{result['packet_loss']}%"
                )

                st.caption(
                    f"Packets sent: {result['sent']}  |  "
                    f"Received: {result['received']}"
                )

    else:
        st.info("No computers registered yet.")

    st.markdown(
        '<div class="footer">NETWORK DIAGNOSTIC TOOL · NETWORK MONITORING</div>',
        unsafe_allow_html=True
    )


# COMPUTERS

elif page == "Computers":

    st.markdown(
        '<div class="section-title">COMPUTER MANAGEMENT</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("### Add a Computer")

        with st.form("add_computer", clear_on_submit=True):

            name = st.text_input("Computer Name")
            ip = st.text_input("IP Address")

            submitted = st.form_submit_button(
                "Add Computer",
                use_container_width=True
            )

            if submitted:
                success, message = add_device(name, ip)

                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)

    st.divider()

    st.markdown("### Registered Devices")

    if devices:

        st.dataframe(
            devices,
            use_container_width=True,
            hide_index=True
        )

        selected_ip = st.selectbox(
            "Select a computer to remove",
            [device["ip"] for device in devices]
        )

        if st.button("Remove Computer"):
            remove_device(selected_ip)
            st.success("Computer removed successfully.")
            st.rerun()

    else:
        st.info("No computers registered yet.")


# DIAGNOSTICS

elif page == "Diagnostics":

    st.markdown(
        '<div class="section-title">NETWORK DIAGNOSTICS</div>',
        unsafe_allow_html=True
    )

    st.caption("Connectivity and TCP port analysis.")

    if results:

        for result in results:

            with st.expander(
                f"{result['name']} · {result['ip']} · {result['status']}",
                expanded=True
            ):

                if result["status"] == "Online":
                    st.success("Computer is responding.")
                else:
                    st.warning("No ping response received.")

                col1, col2, col3 = st.columns(3)

                col1.metric("Connectivity", result["status"])

                latency = result["average_latency"]

                col2.metric(
                    "Latency",
                    f"{latency:.2f} ms"
                    if latency is not None else "N/A"
                )

                col3.metric(
                    "Packet Loss",
                    f"{result['packet_loss']}%"
                )

                st.caption(
                    f"Packets sent: {result['sent']} | "
                    f"Packets received: {result['received']}"
                )

                st.markdown("**DNS Information**")

                hostname = result["dns"]["hostname"]

                if hostname:
                    st.write("Hostname:", hostname)
                else:
                    st.caption("No reverse DNS hostname found.")

                st.markdown("**TCP Port Scan**")

                st.dataframe(
                    result["ports"],
                    use_container_width=True,
                    hide_index=True
                )

    else:
        st.info("Add a computer to start diagnostics.")


# DNS TEST

elif page == "DNS Test":

    st.markdown(
        '<div class="section-title">DNS RESOLUTION</div>',
        unsafe_allow_html=True
    )

    with st.container(border=True):

        st.markdown("### Domain Lookup")

        with st.form("dns_test"):

            domain = st.text_input(
                "Domain Name",
                placeholder="google.com"
            )

            dns_submitted = st.form_submit_button(
                "Resolve Domain",
                use_container_width=True
            )

            if dns_submitted:

                dns_result = resolve_domain(domain)

                if dns_result["status"] == "Resolved":

                    st.success("DNS resolution successful.")

                    col1, col2 = st.columns(2)

                    col1.metric("Domain", dns_result["domain"])
                    col2.metric("Resolved IP", dns_result["ip"])

                else:
                    st.error("DNS resolution failed.")


# REPORTS

elif page == "Reports":

    st.markdown(
        '<div class="section-title">DIAGNOSTIC REPORTS</div>',
        unsafe_allow_html=True
    )

    if results:

        col1, col2, col3 = st.columns(3)

        col1.metric("Computers", len(results))
        col2.metric("Online", online)
        col3.metric("No Response", no_response)

        st.divider()

        with st.container(border=True):

            st.markdown("### PDF Network Report")

            st.write(
                "Export your network information and diagnostic results "
                "into a PDF document."
            )

            pdf_report = generate_pdf_report(
                results,
                network_info
            )

            st.download_button(
                label="Download PDF Report",
                data=pdf_report,
                file_name="network_diagnostic_report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

    else:
        st.info("Add at least one computer to generate a report.")
