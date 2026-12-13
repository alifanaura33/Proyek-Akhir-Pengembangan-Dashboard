import streamlit as st
from utils.helpers import APP_TITLE, apply_theme, format_usd
from utils.database import check_connections
from utils.queries import load_dataset
from components.sidebar import (
    render_sidebar_header,
    render_sidebar_filters,
    render_sidebar_status,
)
from components.kpi_cards import render_kpi_card
from components.insights import render_insight_card
from components.charts import (
    build_monthly_trend_chart,
    build_branch_bar_chart,
    build_category_bar_chart,
    build_segment_donut_chart,
    build_top_countries_chart,
    build_top_items_chart,
    build_overview_comparison_chart,
    build_top_customers_chart,
    build_order_value_histogram,
    build_customer_scatter_chart,
)

st.set_page_config(
    page_title=APP_TITLE,
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()
render_sidebar_header()

if "selected_page" not in st.session_state:
    st.session_state.selected_page = "Overview"


def go_to_page(page_name: str):
    st.session_state.selected_page = page_name


is_connected = check_connections()

with st.sidebar:
    nav_choice = st.radio(
        "Navigasi Halaman",
        options=["Overview", "ClassicModels", "Chinook"],
        key="selected_page",
    )
    st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)

if not is_connected:
    render_sidebar_status("Disconnected (Cek XAMPP)", False)
    st.markdown(f'<h1 class="page-title">{APP_TITLE}</h1>', unsafe_allow_html=True)
    st.error(
        "Gagal terhubung ke MySQL. Pastikan **MySQL di XAMPP** menyala (hijau) "
        "dan database `classicmodels` serta `chinook` tersedia."
    )
    st.stop()

# ==============================================================================
# HALAMAN 1: OVERVIEW (BERANDA PROYEK, IDENTITAS TIM & NAVIGASI DATABASE)
# ==============================================================================
if nav_choice == "Overview":
    render_sidebar_status("Connected (MySQL)", True)

    with st.spinner("Memuat ringkasan kedua database dari MySQL..."):
        df_cm = load_dataset("ClassicModels")
        df_ch = load_dataset("Chinook")

    st.markdown(f'<h1 class="page-title">{APP_TITLE}</h1>', unsafe_allow_html=True)
    st.markdown(
        """
        <p class="page-sub">
            Halaman Utama (Overview) — Proyek Analisis Basis Data & Dashboard Interaktif &nbsp;|&nbsp;
            <b>MySQL (ClassicModels & Chinook)</b> • SQLAlchemy • pandas • Streamlit
        </p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    # Kartu Identitas Tim Pengembang (2 Kolom x 2 Baris)
    st.markdown(
        """
        <div style="background:#FFFFFF; border:1px solid #EAE6E8; border-left:4px solid #C77D92; border-radius:12px; padding:18px 20px; margin-bottom:16px;">
            <div style="font-size:11px; font-weight:700; letter-spacing:0.07em; text-transform:uppercase; color:#C77D92; margin-bottom:10px;">
                Identitas Tim Pengembang
            </div>
            <div style="display:grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap:14px 24px; font-size:13.5px; color:#29262D;">
                <div><b>1. Alifa Naura Ramadhani</b><br><span style="color:#85818B;">NIM: 25031030035</span></div>
                <div><b>2. Anggun Istiqo Adiyani</b><br><span style="color:#85818B;">NIM: 25031030039</span></div>
                <div><b>3. Wanda Vella Asyifa</b><br><span style="color:#85818B;">NIM: 25031030049</span></div>
                <div><b>4. Nadia Aiswara Gusti D.</b><br><span style="color:#85818B;">NIM: 25031030105</span></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # 4 Kartu KPI Gabungan Lintas Database
    cm_rev, ch_rev = df_cm["revenue"].sum(), df_ch["revenue"].sum()
    cm_tx, ch_tx = int(df_cm["tx_id"].nunique()), int(df_ch["tx_id"].nunique())
    cm_cust, ch_cust = int(df_cm["customer_id"].nunique()), int(df_ch["customer_id"].nunique())

    o1, o2, o3, o4 = st.columns(4)
    with o1:
        render_kpi_card("Total Omzet Gabungan", format_usd(cm_rev + ch_rev), "ClassicModels + Chinook")
    with o2:
        render_kpi_card("Total Transaksi Gabungan", f"{cm_tx + ch_tx:,}", f"{cm_tx:,} Orders + {ch_tx:,} Invoices")
    with o3:
        render_kpi_card("Rata-rata Order (B2B)", format_usd(cm_rev / cm_tx), "Average Order Value ClassicModels")
    with o4:
        render_kpi_card("Rata-rata Invoice (B2C)", format_usd(ch_rev / ch_tx), "Average Invoice Value Chinook")

    st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

    # Deskripsi Singkat Kedua Database + Tombol Navigasi + Grafik Perbandingan
    col_desc, col_chart = st.columns([1.15, 1.0])
    with col_desc:
        st.markdown("<div class='section-title'>Deskripsi & Navigasi Database</div>", unsafe_allow_html=True)
        render_insight_card(
            "1. Database ClassicModels (Distribusi Otomotif B2B — 8 Tabel)",
            "Merekam transaksi penjualan grosir model kendaraan klasik (<i>orders, orderdetails, products, productlines, customers, employees, offices, payments</i>). "
            f"Menghasilkan total omzet <b>{format_usd(cm_rev)}</b> dari <b>{cm_tx:,}</b> pesanan dan <b>{cm_cust}</b> pelanggan korporat.",
            tag="Database 1",
        )
        st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
        st.button(
            "Buka Dashboard ClassicModels →",
            on_click=go_to_page,
            args=("ClassicModels",),
            use_container_width=True,
        )

        st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)
        render_insight_card(
            "2. Database Chinook (Toko Media Digital B2C — 11 Tabel)",
            "Merekam transaksi ritel musik digital lintas negara (<i>Invoice, InvoiceLine, Track, Album, Artist, Genre, MediaType, Customer, Employee</i>). "
            f"Menghasilkan total pendapatan <b>{format_usd(ch_rev)}</b> dari <b>{ch_tx:,}</b> invoice dan <b>{ch_cust}</b> pelanggan individu.",
            tag="Database 2",
        )
        st.markdown("<div style='height:8px;'></div>", unsafe_allow_html=True)
        st.button(
            "Buka Dashboard Chinook →",
            on_click=go_to_page,
            args=("Chinook",),
            use_container_width=True,
        )

    with col_chart:
        st.markdown("<div class='section-title'>Perbandingan Pendapatan B2B vs B2C</div>", unsafe_allow_html=True)
        st.plotly_chart(build_overview_comparison_chart(df_cm, df_ch), use_container_width=True)
        render_insight_card(
            "Perbedaan Karakteristik Bisnis",
            "<b>ClassicModels (B2B)</b> memiliki jumlah transaksi lebih sedikit tetapi nilai per transaksi sangat besar (grosir), "
            "sedangkan <b>Chinook (B2C)</b> memiliki frekuensi transaksi lebih tinggi dengan nominal mikro per pembelian lagu.",
            tag="Ringkasan Komparatif",
        )

    st.stop()

# ==============================================================================
# HALAMAN 2 & 3: DASHBOARD ANALITIK CLASSICMODELS / CHINOOK
# ==============================================================================
db_choice = nav_choice

with st.spinner(f"Memuat data {db_choice} dari MySQL..."):
    df_raw = load_dataset(db_choice)

start_date, end_date, sel_branches, sel_categories = render_sidebar_filters(df_raw, db_choice)
render_sidebar_status("Connected (MySQL)", True)

# Terapkan Filter Analisis
df = df_raw[
    (df_raw["tx_date"] >= start_date)
    & (df_raw["tx_date"] <= end_date)
    & (df_raw["branch"].isin(sel_branches))
    & (df_raw["category"].isin(sel_categories))
].copy()

# Header Utama
st.markdown(f'<h1 class="page-title">{APP_TITLE}</h1>', unsafe_allow_html=True)
st.markdown(
    f"""
    <p class="page-sub">
        Dashboard Analisis <b>{db_choice}</b> &nbsp;|&nbsp; MySQL • SQLAlchemy • pandas • Streamlit &nbsp;|&nbsp;
        Periode aktif: <b style="color:#29262D;">{start_date.strftime('%d %b %Y')} – {end_date.strftime('%d %b %Y')}</b>
    </p>
    """,
    unsafe_allow_html=True,
)
st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

# Empty State jika filter dikosongkan
if df.empty:
    st.markdown(
        """
        <div class="velora-card" style="text-align:center; padding:42px 20px;">
            <div style="font-family:'Manrope',sans-serif; font-size:17px; font-weight:600; color:#29262D;">
                Tidak ada data yang cocok dengan filter
            </div>
            <div style="font-size:13.5px; color:#85818B; margin-top:4px;">
                Silakan klik tombol <b>Reset Filter</b> pada sidebar kiri atau pilih minimal satu kategori dan cabang.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

# 5 Kartu KPI Utama
total_rev = df["revenue"].sum()
total_tx = int(df["tx_id"].nunique())
total_units = int(df["quantity"].sum())
unique_cust = int(df["customer_id"].nunique())
avg_tx = total_rev / total_tx if total_tx > 0 else 0.0

tx_label = "Orders" if db_choice == "ClassicModels" else "Invoices"
unit_label = "Unit produk terjual" if db_choice == "ClassicModels" else "Track lagu terjual"

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    render_kpi_card("Pendapatan", format_usd(total_rev), f"Total omzet {db_choice}")
with k2:
    render_kpi_card("Transaksi", f"{total_tx:,}", f"Jumlah {tx_label} unik")
with k3:
    render_kpi_card("Volume Item", f"{total_units:,}", unit_label)
with k4:
    render_kpi_card("Pelanggan Unik", f"{unique_cust:,}", "Pelanggan aktif terfilter")
with k5:
    render_kpi_card("Rata-rata Transaksi", format_usd(avg_tx), f"Pendapatan per {tx_label[:-1].lower()}")

st.markdown("<div style='height:16px;'></div>", unsafe_allow_html=True)

# 4 Tab Utama
tab_ringkasan, tab_pola, tab_segmentasi, tab_definisi = st.tabs(
    ["Ringkasan & Insight", "Pola Pembelian", "Segmentasi Data & Unduh", "Definisi KPI & Metodologi"]
)

# ==============================================================================
# TAB 1: RINGKASAN & INSIGHT (3 INSIGHT ANALISIS + 6 GRAFIK VISUALISASI)
# ==============================================================================
with tab_ringkasan:
    cat_grp = df.groupby("category")["revenue"].sum()
    top_cat, top_cat_rev = cat_grp.idxmax(), cat_grp.max()
    top_cat_share = (top_cat_rev / total_rev * 100) if total_rev > 0 else 0.0

    country_grp = df.groupby("country")["revenue"].sum()
    top_country, top_country_rev = country_grp.idxmax(), country_grp.max()
    top_country_share = (top_country_rev / total_rev * 100) if total_rev > 0 else 0.0

    branch_grp = df.groupby("branch")["revenue"].sum()
    top_branch, top_branch_rev = branch_grp.idxmax(), branch_grp.max()

    cat_term = "lini produk" if db_choice == "ClassicModels" else "genre musik"
    branch_term = "kantor cabang" if db_choice == "ClassicModels" else "format media"

    ins1, ins2, ins3 = st.columns(3)
    with ins1:
        render_insight_card(
            f"1. Dominasi {cat_term.title()}",
            f"Kategori <b style='color:#29262D;'>{top_cat}</b> memimpin penjualan dengan omzet "
            f"<b style='color:#C77D92;'>{format_usd(top_cat_rev)}</b> atau <b>{top_cat_share:.1f}%</b> "
            f"dari total pendapatan terfilter.",
            tag="Insight 1 — Produk",
        )
    with ins2:
        render_insight_card(
            "2. Konsentrasi Pasar & Operasional",
            f"Pasar <b style='color:#29262D;'>{top_country}</b> menyumbang <b>{top_country_share:.1f}%</b> "
            f"({format_usd(top_country_rev)}), ditopang performa {branch_term} <b style='color:#C77D92;'>{top_branch}</b> "
            f"sebesar <b>{format_usd(top_branch_rev)}</b>.",
            tag="Insight 2 — Pasar",
        )
    with ins3:
        avg_items_per_tx = total_units / total_tx if total_tx > 0 else 0.0
        render_insight_card(
            "3. Perilaku Pembelian Pelanggan",
            f"Sebanyak <b>{unique_cust:,}</b> pelanggan menghasilkan <b>{total_tx:,}</b> transaksi dengan "
            f"rata-rata belanja <b style='color:#C77D92;'>{format_usd(avg_tx)}</b> dan <b>{avg_items_per_tx:.1f}</b> item per transaksi.",
            tag="Insight 3 — Pelanggan",
        )

    st.markdown("<div style='height:14px;'></div>", unsafe_allow_html=True)

    # Baris Grafik 1: Tren Bulanan + Pendapatan per Cabang/Media
    r1_c1, r1_c2 = st.columns([1.45, 1.0])
    with r1_c1:
        st.markdown("<div class='section-title'>Tren pendapatan bulanan</div>", unsafe_allow_html=True)
        st.plotly_chart(build_monthly_trend_chart(df), use_container_width=True)

    with r1_c2:
        branch_title = (
            "Pendapatan per cabang kantor"
            if db_choice == "ClassicModels"
            else "Pendapatan per tipe media"
        )
        branch_x = "Kantor Cabang" if db_choice == "ClassicModels" else "Tipe Media"
        st.markdown(f"<div class='section-title'>{branch_title}</div>", unsafe_allow_html=True)
        st.plotly_chart(build_branch_bar_chart(df, x_label=branch_x), use_container_width=True)

    # Baris Grafik 2: Pendapatan per Kategori + Proporsi Segmen (Donat)
    r2_c1, r2_c2 = st.columns([1.45, 1.0])
    with r2_c1:
        cat_title = (
            "Pendapatan per lini produk"
            if db_choice == "ClassicModels"
            else "Top 15 genre musik berdasarkan pendapatan"
        )
        cat_x = "Product Line" if db_choice == "ClassicModels" else "Genre"
        st.markdown(f"<div class='section-title'>{cat_title}</div>", unsafe_allow_html=True)
        st.plotly_chart(build_category_bar_chart(df, x_label=cat_x), use_container_width=True)

    with r2_c2:
        donut_title = (
            "Proporsi transaksi menurut wilayah"
            if db_choice == "ClassicModels"
            else "Proporsi transaksi menurut tipe media"
        )
        st.markdown(f"<div class='section-title'>{donut_title}</div>", unsafe_allow_html=True)
        st.plotly_chart(build_segment_donut_chart(df), use_container_width=True)

    # Baris Grafik 3: Top 10 Negara + Top 10 Produk/Lagu
    r3_c1, r3_c2 = st.columns(2)
    with r3_c1:
        st.markdown(
            "<div class='section-title'>Top 10 negara dengan pendapatan tertinggi</div>",
            unsafe_allow_html=True,
        )
        st.plotly_chart(build_top_countries_chart(df), use_container_width=True)

    with r3_c2:
        item_title = (
            "Top 10 produk dengan pendapatan tertinggi"
            if db_choice == "ClassicModels"
            else "Top 10 lagu dengan pendapatan tertinggi"
        )
        item_y = "Produk" if db_choice == "ClassicModels" else "Judul Lagu"
        st.markdown(f"<div class='section-title'>{item_title}</div>", unsafe_allow_html=True)
        st.plotly_chart(build_top_items_chart(df, y_label=item_y), use_container_width=True)

# ==============================================================================
# TAB 2: POLA PEMBELIAN PELANGGAN (TOP ACCOUNTS, HISTOGRAM & SCATTER PLOT)
# ==============================================================================
with tab_pola:
    cust_summary = (
        df.groupby(["customer_id", "customer_name"], as_index=False)
        .agg(revenue=("revenue", "sum"), tx_count=("tx_id", "nunique"))
        .sort_values("revenue", ascending=False)
    )
    top_cust_name = cust_summary.iloc[0]["customer_name"]
    top_cust_rev = cust_summary.iloc[0]["revenue"]
    top_cust_tx = int(cust_summary.iloc[0]["tx_count"])
    median_order = df.groupby("tx_id")["revenue"].sum().median()

    cust_role = "pelanggan korporat (Key Account)" if db_choice == "ClassicModels" else "pelanggan ritel"
    render_insight_card(
        f"Analisis Perilaku & Nilai Pelanggan — {db_choice}",
        f"Pelanggan dengan kontribusi tertinggi adalah <b style='color:#29262D;'>{top_cust_name}</b> "
        f"dengan total belanja <b style='color:#C77D92;'>{format_usd(top_cust_rev)}</b> dari <b>{top_cust_tx:,}</b> transaksi. "
        f"Nilai tengah (median) per transaksi berada di angka <b style='color:#29262D;'>{format_usd(median_order)}</b>.",
        tag="Insight Pola Pembelian",
    )

    st.markdown("<div style='height:12px;'></div>", unsafe_allow_html=True)

    st.markdown(
        f"<div class='section-title'>Top 10 {cust_role} berdasarkan total belanja</div>",
        unsafe_allow_html=True,
    )
    st.plotly_chart(build_top_customers_chart(df), use_container_width=True)

    p_c1, p_c2 = st.columns(2)
    with p_c1:
        st.markdown(
            "<div class='section-title'>Distribusi nilai per transaksi (Histogram)</div>",
            unsafe_allow_html=True,
        )
        st.plotly_chart(build_order_value_histogram(df), use_container_width=True)

    with p_c2:
        st.markdown(
            "<div class='section-title'>Korelasi volume item vs total belanja (Scatter Plot)</div>",
            unsafe_allow_html=True,
        )
        st.plotly_chart(build_customer_scatter_chart(df), use_container_width=True)

# ==============================================================================
# TAB 3: SEGMENTASI DATA & UNDUH
# ==============================================================================
with tab_segmentasi:
    st.markdown(
        f"<div class='section-title'>Ringkasan Segmentasi Kategori — {db_choice}</div>",
        unsafe_allow_html=True,
    )
    seg_table = (
        df.groupby("category", as_index=False)
        .agg(
            transaksi=("tx_id", "nunique"),
            pelanggan_unik=("customer_id", "nunique"),
            volume_item=("quantity", "sum"),
            pendapatan=("revenue", "sum"),
        )
        .sort_values("pendapatan", ascending=False)
    )
    seg_table["kontribusi_pct"] = (seg_table["pendapatan"] / seg_table["pendapatan"].sum() * 100).round(2)

    st.dataframe(
        seg_table.rename(
            columns={
                "category": "Kategori",
                "transaksi": "Jumlah Transaksi",
                "pelanggan_unik": "Pelanggan Unik",
                "volume_item": "Volume Item",
                "pendapatan": "Pendapatan (USD)",
                "kontribusi_pct": "Kontribusi (%)",
            }
        ),
        use_container_width=True,
        hide_index=True,
    )

    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=f"Unduh Dataset Terfilter ({db_choice}.csv)",
        data=csv_data,
        file_name=f"data_{db_choice.lower()}_terfilter.csv",
        mime="text/csv",
    )

    st.markdown(
        "<div class='section-title'>Pratinjau Data Transaksi Terfilter (100 Baris Pertama)</div>",
        unsafe_allow_html=True,
    )
    st.dataframe(df.head(100), use_container_width=True, hide_index=True)

# ==============================================================================
# TAB 4: DEFINISI KPI & METODOLOGI
# ==============================================================================
with tab_definisi:
    st.markdown(
        """
        <div class="velora-card">
            <div style="font-family:'Manrope',sans-serif; font-size:17px; font-weight:700; color:#29262D; margin-bottom:10px;">
                Definisi dan Grain Fakta
            </div>
            <ul style="font-size:13.5px; color:#29262D; line-height:1.75; padding-left:18px; margin:0;">
                <li><b>Pendapatan:</b> <code>SUM(quantityOrdered * priceEach)</code> pada ClassicModels (status non-cancelled) atau <code>SUM(UnitPrice * Quantity)</code> pada Chinook dalam rentang tanggal terpilih.</li>
                <li><b>Transaksi:</b> Jumlah <code>orderNumber</code> unik (ClassicModels) atau <code>InvoiceId</code> unik (Chinook) dalam periode aktif.</li>
                <li><b>Volume Item:</b> Total kuantitas unit produk atau track lagu yang terjual pada baris detail transaksi.</li>
                <li><b>Pelanggan Unik:</b> Jumlah <code>customerNumber</code> / <code>CustomerId</code> unik yang melakukan pembelian pada data terfilter.</li>
                <li><b>Rata-rata Transaksi:</b> Rasio <code>Pendapatan / Jumlah Transaksi</code> (Average Order Value / Average Invoice Value).</li>
            </ul>
            <div style="margin-top:14px; padding-top:12px; border-top:1px solid #EAE6E8; font-size:12.5px; color:#85818B; line-height:1.6;">
                <b>Catatan Metodologi:</b> Setiap baris detail transaksi (<code>orderdetails</code> / <code>invoiceline</code>) menjadi grain fakta utama sehingga agregasi per kategori produk, genre, negara, dan cabang dapat dihitung secara konsisten tanpa duplikasi nilai pendapatan.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )