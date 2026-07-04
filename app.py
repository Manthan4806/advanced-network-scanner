import streamlit as st
import time
import os
from datetime import datetime
import pandas as pd
import plotly.express as px

from scanner import scan_ports


# ---------------- PAGE ---------------- #

st.set_page_config(
    page_title="Advanced Network Scanner",
    page_icon="🔍",
    layout="wide"
)


# ---------------- HEADER ---------------- #

st.title("🔍 Advanced Network Scanner")

st.write(
    "Fast multithreaded network scanner built using "
    "Python, Socket Programming and Streamlit."
)

st.info("""
### 🚀 Features

- Multithreaded Port Scanning
- Banner Grabbing
- Service Detection
- TXT Report Export
- CSV Report Export
- Scan History
- Host Information
""")


# ---------------- SIDEBAR ---------------- #

st.sidebar.title("📂 Scan History")

if os.path.isdir("reports"):
    st.sidebar.caption(
        f"Total Reports: {len(os.listdir('reports'))}"
    )

    if st.sidebar.button("🗑 Clear History"):

        for report in os.listdir("reports"):

            os.remove(
                os.path.join(
                    "reports",
                    report
                )
            )

        st.rerun()

    reports = sorted(
        os.listdir("reports"),
        reverse=True
    )

    if reports:

        for report in reports[:10]:
            st.sidebar.markdown(
        f"📄 **{report}**"
    )

    else:

        st.sidebar.info(
            "No reports yet."
        )


# ---------------- INPUT ---------------- #

st.subheader("🎯 Scan Configuration")

target = st.text_input(
    "Target Domain/IP",
    placeholder="Example: google.com"
)
scan_type = st.selectbox(
    "🎯 Scan Type",
    [
        "Custom",
        "Web Server",
        "Top 100 Ports",
        "Top 1000 Ports"
    ]
)
col1, col2 = st.columns(2)


if scan_type == "Web Server":

    default_start = 20
    default_end = 443

elif scan_type == "Top 100 Ports":

    default_start = 1
    default_end = 100

elif scan_type == "Top 1000 Ports":

    default_start = 1
    default_end = 1000

else:

    default_start = 1
    default_end = 100


col1, col2 = st.columns(2)

with col1:

    start_port = st.number_input(
        "Start Port",
        min_value=1,
        max_value=65535,
        value=default_start
    )

with col2:

    end_port = st.number_input(
        "End Port",
        min_value=1,
        max_value=65535,
        value=default_end
    )


start_scan = st.button(
    "🚀 Start Scan",
    use_container_width=True
)


# ---------------- SCAN ---------------- #

if start_scan:

    if not target:

        st.warning(
            "Please enter a target."
        )

    else:

        try:

            start_time = time.time()

            progress_bar = st.progress(0)

            status = st.empty()

            def update_progress(progress):

                progress_bar.progress(progress)

                status.write(
                    f"Scanning... {int(progress * 100)}%"
                )

            ip, ports = scan_ports(
                target,
                int(start_port),
                int(end_port),
                update_progress
            )

            

            progress_bar.progress(1.0)

            status.success(
                "✅ Scan Complete!"
            )

            end_time = time.time()

            duration = round(
                end_time - start_time,
                2
            )
            if ports:

                # ---------------- HOST INFORMATION ---------------- #

                st.subheader("🖥 Host Information")

                host_col1, host_col2 = st.columns(2)

                with host_col1:

                    st.write("**Hostname**")
                    st.success(target)

                    st.write("**Resolved IP**")
                    st.success(ip)

                with host_col2:

                    st.write("**Host Status**")
                    st.success("🟢 Reachable")

                    st.write("**Ports Scanned**")
                    st.success(
                        end_port - start_port + 1
                    )

                st.divider()

                # ---------------- SUMMARY ---------------- #

                st.subheader("📊 Scan Summary")

                c1, c2, c3, c4 = st.columns(4)

                with c1:

                    st.metric(
                        "Resolved IP",
                        ip
                    )

                with c2:

                    st.metric(
                        "Open Ports",
                        len(ports)
                    )

                with c3:

                    st.metric(
                        "Ports Scanned",
                        end_port - start_port + 1
                    )

                with c4:

                    st.metric(
                        "Duration",
                        f"{duration} sec"
                    )

                st.divider()

                # ---------------- RESULTS ---------------- #

                st.subheader("📋 Scan Results")

                table_data = []

                report = ""

                for port, service, banner, risk in ports:

                    banner_text = (
                        "-"
                        if banner == "N/A"
                        else banner
                    )

                    table_data.append(
                        {
                            "Port": port,
                            "Service": service,
                            "Banner": banner_text,
                            "Risk": risk,
                            "Status": "OPEN"
                        }
                    )

                    report += (
                        f"Port: {port}\n"
                        f"Service: {service}\n"
                        f"Banner: {banner_text}\n"
                        f"Risk: {risk}\n"
                        f"Status: OPEN\n\n"
                    )

                df = pd.DataFrame(
                    table_data
                )

                search = st.text_input(
                "🔍 Search Service",
                 placeholder="Example: HTTP"
                )
                
                

                if search:

                    df = df[
                        df["Service"].str.contains(
                            search,
                            case=False,
                            na=False
                        )
                    ]

                st.dataframe(
                    df,
                    width="stretch"
                )

                st.subheader("📊 Port Distribution")

                fig = px.pie(
                    df,
                    names="Service",
                    title="Open Services"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                # ---------------- DOWNLOADS ---------------- #

                col1, col2 = st.columns(2)

                with col1:

                    st.download_button(
                        label="📄 Download TXT Report",
                        data=report,
                        file_name="scan_report.txt",
                        mime="text/plain",
                        use_container_width=True
                    )

                with col2:

                    csv = df.to_csv(
                        index=False
                    )

                    st.download_button(
                        label="📊 Download CSV Report",
                        data=csv,
                        file_name="scan_report.csv",
                        mime="text/csv",
                        use_container_width=True
                    )

            else:

                st.warning(
                    "No open ports found."
                )

                report = "No open ports found."
                            # ---------------- SAVE REPORT ---------------- #

            if not os.path.exists("reports"):
                os.makedirs("reports")

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            filename = (
                f"reports/scan_{timestamp}.txt"
            )

            with open(
                filename,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(f"Target: {target}\n")
                file.write(f"IP Address: {ip}\n")
                file.write(
                    f"Ports Scanned: {end_port-start_port+1}\n"
                )
                file.write(
                    f"Open Ports: {len(ports)}\n"
                )
                file.write(
                    f"Scan Duration: {duration} sec\n\n"
                )
                file.write(report)

            st.success(
                "✅ Scan completed successfully!"
            )

            st.info(
                f"Report saved as {filename}"
            )

        except Exception as e:

            st.error(
                f"❌ Error: {e}"
            )

st.markdown("---")

st.caption(
    "Built with Python • Streamlit • Socket Programming • Multithreading"
)