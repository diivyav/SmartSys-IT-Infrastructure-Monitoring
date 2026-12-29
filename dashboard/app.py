import sys
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px

# ============================================================
# 1. PROJECT CONFIGURATION
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from database.database_manager import DatabaseManager
from monitoring.system_monitor import SystemMonitor
from monitoring.network_monitor import NetworkMonitor
from incident_management.incident_manager import IncidentManager


st.set_page_config(
    page_title="SmartSys | IT Monitoring",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. PROFESSIONAL DASHBOARD STYLING
# ============================================================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

div[data-testid="stMetric"] {
    background: rgba(128, 128, 128, 0.10);
    border: 1px solid rgba(128, 128, 128, 0.25);
    padding: 20px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    font-weight: 700;
}

section[data-testid="stSidebar"] {
    border-right: 1px solid rgba(128,128,128,0.2);
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. INITIALIZE APPLICATION COMPONENTS
# ============================================================

@st.cache_resource
def initialize_components():

    database = DatabaseManager()

    system_monitor = SystemMonitor(database)

    network_monitor = NetworkMonitor()

    incident_manager = IncidentManager(database)

    return (
        database,
        system_monitor,
        network_monitor,
        incident_manager
    )


try:

    (
        database,
        system_monitor,
        network_monitor,
        incident_manager
    ) = initialize_components()

except Exception as error:

    st.error(f"Application initialization failed: {error}")
    st.stop()


# ============================================================
# 4. HEADER
# ============================================================

header_col1, header_col2 = st.columns([4, 1])

with header_col1:

    st.title("🖥️ SmartSys")

    st.subheader(
        "Intelligent IT Infrastructure Monitoring System"
    )

    st.caption(
        "Monitor system performance, network availability "
        "and infrastructure incidents."
    )

with header_col2:

    st.write("")

    if st.button("🔄 Refresh Dashboard", use_container_width=True):
        st.rerun()


st.divider()


# ============================================================
# 5. SIDEBAR
# ============================================================

st.sidebar.title("🖥️ SmartSys")

st.sidebar.caption(
    "Infrastructure Monitoring Platform"
)

st.sidebar.divider()

st.sidebar.markdown("### Monitoring Status")

st.sidebar.success("Dashboard operational")

st.sidebar.info(
    "System metrics refresh every 5 seconds."
)

st.sidebar.divider()

st.sidebar.markdown("### Project Information")

st.sidebar.write("**Platform:** SmartSys")

st.sidebar.write("**Database:** SQLite")

st.sidebar.write("**Language:** Python")

st.sidebar.write("**Interface:** Streamlit")

st.sidebar.write("**Visualization:** Plotly")


# ============================================================
# 6. LIVE SYSTEM MONITORING
# ============================================================

st.header("🟢 Live System Health")


@st.fragment(run_every="5s")
def display_live_monitoring():

    try:

        metrics = system_monitor.get_system_metrics()

        if not metrics or "error" in metrics:

            st.error(
                metrics.get("error", "Unable to collect system metrics.")
            )
            return

        health = system_monitor.check_system_health(metrics)

        # Automatically generate incidents from health alerts.
        for alert in health.get("alerts", []):

            alert_text = str(alert)

            if "disk" in alert_text.lower():
                severity = "CRITICAL"

            elif "memory" in alert_text.lower():
                severity = "HIGH"

            else:
                severity = "HIGH"

            incident_manager.create_incident(
                description=alert_text,
                severity=severity
            )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "CPU Usage",
            f"{metrics['cpu_usage']}%"
        )

        col2.metric(
            "RAM Usage",
            f"{metrics['ram_usage']}%"
        )

        col3.metric(
            "Disk Usage",
            f"{metrics['disk_usage']}%"
        )

        col4.metric(
            "Available RAM",
            f"{metrics['available_ram_gb']} GB"
        )

        status = health.get("status", "UNKNOWN")

        if status == "HEALTHY":

            st.success("System Status: HEALTHY")

        elif status == "WARNING":

            st.warning("System Status: WARNING")

        else:

            st.error(f"System Status: {status}")

        alerts = health.get("alerts", [])

        if alerts:

            with st.expander("View System Alerts", expanded=True):

                for alert in alerts:
                    st.warning(str(alert))

        else:

            st.success("No active system alerts.")

        st.caption(
            f"Last updated: {metrics.get('timestamp', 'Unavailable')}"
        )

    except Exception as error:

        st.error(f"System monitoring error: {error}")


display_live_monitoring()


# ============================================================
# 7. HISTORICAL PERFORMANCE ANALYTICS
# ============================================================

st.divider()

st.header("📊 Historical Performance Analytics")

try:

    history = database.get_system_metrics(limit=100)

    if history:

        history_df = pd.DataFrame(history)

        history_df["timestamp"] = pd.to_datetime(
            history_df["timestamp"]
        )

        history_df = history_df.sort_values("timestamp")

        fig = px.line(
            history_df,
            x="timestamp",
            y=["cpu_usage", "ram_usage", "disk_usage"],
            title="System Resource Utilization",
            labels={
                "timestamp": "Monitoring Time",
                "value": "Usage (%)",
                "variable": "System Resource"
            },
            template="plotly_dark"
        )

        fig.update_layout(
            hovermode="x unified",
            legend_title="Resource",
            height=430
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.download_button(
            label="⬇️ Download System History",
            data=history_df.to_csv(index=False).encode("utf-8"),
            file_name="smartsys_system_history.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "Historical metrics will appear after monitoring collects data."
        )

except Exception as error:

    st.error(f"Historical analytics error: {error}")


# ============================================================
# 8. NETWORK CONNECTIVITY MONITORING
# ============================================================

st.divider()

st.header("🌐 Network Connectivity Monitoring")

st.write(
    "Test TCP connectivity to selected external endpoints."
)

endpoints = [
    ("google.com", 443),
    ("github.com", 443),
    ("microsoft.com", 443)
]

if st.button("🔍 Run Network Connectivity Check"):

    with st.spinner("Testing network connectivity..."):

        try:

            results = network_monitor.monitor_endpoints(endpoints)

            if results:

                network_df = pd.DataFrame(results)

                st.dataframe(
                    network_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.warning("No network results were returned.")

        except Exception as error:

            st.error(
                f"Network monitoring failed: {error}"
            )


# ============================================================
# 9. INCIDENT MANAGEMENT
# ============================================================

st.divider()

st.header("🚨 Incident Management")

try:

    incidents = incident_manager.get_all_incidents()

    statistics = incident_manager.get_incident_statistics()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Incidents",
        statistics["total_incidents"]
    )

    col2.metric(
        "Open Incidents",
        statistics["open_incidents"]
    )

    col3.metric(
        "Resolved Incidents",
        statistics["resolved_incidents"]
    )

    # --------------------------------------------------------
    # INCIDENT RECORDS
    # --------------------------------------------------------

    st.subheader("Incident Records")

    if incidents:

        incident_df = pd.DataFrame(incidents)

        # ----------------------------------------------------
        # SEARCH AND FILTERS
        # ----------------------------------------------------

        filter_col1, filter_col2, filter_col3 = st.columns(3)

        with filter_col1:

            search_text = st.text_input(
                "Search incidents",
                placeholder="Search ID or description"
            )

        with filter_col2:

            severity_filter = st.selectbox(
                "Severity",
                ["ALL", "CRITICAL", "HIGH", "MEDIUM", "LOW"]
            )

        with filter_col3:

            status_filter = st.selectbox(
                "Status",
                ["ALL", "OPEN", "RESOLVED"]
            )

        filtered_df = incident_df.copy()

        if search_text:

            description_match = (
                filtered_df["description"]
                .astype(str)
                .str.contains(
                    search_text,
                    case=False,
                    na=False
                )
            )

            id_match = (
                filtered_df["incident_id"]
                .astype(str)
                .str.contains(
                    search_text,
                    case=False,
                    na=False
                )
            )

            filtered_df = filtered_df[
                description_match | id_match
            ]

        if severity_filter != "ALL":

            filtered_df = filtered_df[
                filtered_df["severity"] == severity_filter
            ]

        if status_filter != "ALL":

            filtered_df = filtered_df[
                filtered_df["status"] == status_filter
            ]

        # ----------------------------------------------------
        # VISUAL SEVERITY INDICATORS
        # ----------------------------------------------------

        severity_icons = {
            "CRITICAL": "🔴 CRITICAL",
            "HIGH": "🟠 HIGH",
            "MEDIUM": "🟡 MEDIUM",
            "LOW": "🟢 LOW"
        }

        display_df = filtered_df.copy()

        display_df["severity_indicator"] = (
            display_df["severity"]
            .map(severity_icons)
            .fillna("⚪ UNKNOWN")
        )

        display_df["status_indicator"] = (
            display_df["status"]
            .map({
                "OPEN": "🔴 OPEN",
                "RESOLVED": "🟢 RESOLVED"
            })
            .fillna(display_df["status"])
        )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            f"Displaying {len(filtered_df)} of {len(incident_df)} incidents."
        )

        # ----------------------------------------------------
        # DOWNLOAD INCIDENT REPORT
        # ----------------------------------------------------

        st.download_button(
            label="⬇️ Download Incident Report (CSV)",
            data=incident_df.to_csv(index=False).encode("utf-8"),
            file_name="smartsys_incident_report.csv",
            mime="text/csv"
        )

        # ----------------------------------------------------
        # RESOLVE INCIDENT
        # ----------------------------------------------------

        open_incidents = [
            incident for incident in incidents
            if incident["status"] == "OPEN"
        ]

        if open_incidents:

            st.divider()

            st.subheader("Resolve an Incident")

            incident_options = {
                incident["incident_id"]: (
                    f"{incident['incident_id']} | "
                    f"{incident['severity']} | "
                    f"{incident['description']}"
                )
                for incident in open_incidents
            }

            selected_incident = st.selectbox(
                "Select an open incident",
                options=list(incident_options.keys()),
                format_func=lambda x: incident_options[x]
            )

            if st.button("✅ Mark Incident as Resolved"):

                success = incident_manager.resolve_incident(
                    selected_incident
                )

                if success:

                    st.success("Incident successfully resolved.")

                    st.rerun()

                else:

                    st.error("Unable to resolve this incident.")

        else:

            st.success("There are no open incidents.")

    else:

        st.info("No incidents have been recorded yet.")

except Exception as error:

    st.error(f"Incident management error: {error}")


# ============================================================
# 10. SYSTEM INFORMATION
# ============================================================

st.divider()

st.header("💻 System Information")

try:

    system_info = system_monitor.get_system_metrics()

    if "error" not in system_info:

        info_col1, info_col2 = st.columns(2)

        with info_col1:

            st.write(
                f"**Operating System:** "
                f"{system_info['operating_system']}"
            )

            st.write(
                f"**Processor:** {system_info['processor']}"
            )

        with info_col2:

            st.write(
                f"**Total RAM:** "
                f"{system_info['total_ram_gb']} GB"
            )

            st.write(
                f"**Free Disk:** "
                f"{system_info['free_disk_gb']} GB"
            )

    else:

        st.error(system_info["error"])

except Exception as error:

    st.error(f"System information error: {error}")


# ============================================================
# 11. FOOTER
# ============================================================

st.divider()

st.caption(
    "SmartSys | Intelligent IT Infrastructure Monitoring System"
)

st.caption(
    "Built with Python | SQLite | Streamlit | Pandas | Plotly"
)