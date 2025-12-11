import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="Kalkulator Finansial",
    page_icon="💰",
    layout="wide"
)

# --- 2. FUNGSI LOGIKA (BACKEND) ---

def hitung_tabungan(saldo_awal, setoran_bulanan, bunga_tahunan, tahun):
    """Menghitung proyeksi tabungan bunga majemuk"""
    bulan = int(tahun * 12)
    bunga_bulanan = (bunga_tahunan / 100) / 12
    
    saldo_history = np.zeros(bulan + 1)
    saldo_history[0] = saldo_awal
    saldo_saat_ini = saldo_awal
    
    for i in range(1, bulan + 1):
        bunga_didapat = saldo_saat_ini * bunga_bulanan
        saldo_saat_ini += setoran_bulanan + bunga_didapat
        saldo_history[i] = saldo_saat_ini
        
    return saldo_history

def hitung_pinjaman(jumlah_pinjaman, bunga_tahunan, tahun):
    """Menghitung amortisasi pinjaman cicilan tetap"""
    bulan = int(tahun * 12)
    bunga_bulanan = (bunga_tahunan / 100) / 12
    
    # Rumus PMT (Payment)
    if bunga_bulanan > 0:
        cicilan = jumlah_pinjaman * (bunga_bulanan * (1 + bunga_bulanan)**bulan) / ((1 + bunga_bulanan)**bulan - 1)
    else:
        cicilan = jumlah_pinjaman / bulan

    sisa_utang = np.zeros(bulan + 1)
    sisa_utang[0] = jumlah_pinjaman
    current_utang = jumlah_pinjaman
    
    hist_bunga = np.zeros(bulan + 1)
    hist_pokok = np.zeros(bulan + 1)
    
    for i in range(1, bulan + 1):
        bunga_dibayar = current_utang * bunga_bulanan
        pokok_dibayar = cicilan - bunga_dibayar
        current_utang -= pokok_dibayar
        
        # Mencegah nilai negatif (karena floating point rounding)
        if current_utang < 0: current_utang = 0
            
        sisa_utang[i] = current_utang
        hist_bunga[i] = bunga_dibayar
        hist_pokok[i] = pokok_dibayar
        
    return sisa_utang, cicilan, hist_bunga, hist_pokok

# --- 3. FUNGSI VISUALISASI ---

def plot_grafik(data_y, judul, label_y):
    """Membuat grafik Matplotlib untuk Streamlit"""
    fig, ax = plt.subplots(figsize=(10, 5))
    bulan = np.arange(len(data_y))
    
    ax.plot(bulan, data_y, color='#008080', linewidth=2.5) # Warna Teal
    ax.fill_between(bulan, data_y, color='#008080', alpha=0.1)
    
    ax.set_title(judul, fontsize=12, fontweight='bold')
    ax.set_xlabel('Bulan ke-')
    ax.set_ylabel(label_y)
    ax.grid(True, linestyle='--', alpha=0.5)
    
    # Format sumbu Y agar tidak muncul notasi ilmiah (misal 1e7)
    ax.ticklabel_format(style='plain', axis='y')
    
    return fig

# --- 4. ANTARMUKA PENGGUNA (UI STREAMLIT) ---

st.title("📊 Kalkulator Finansial Pintar")
st.markdown("---")

# Sidebar (Menu Kiri)
with st.sidebar:
    st.header("⚙️ Pengaturan")
    tipe_kalkulator = st.radio("Pilih Mode Perhitungan:", ["Tabungan", "Pinjaman"])
    st.info("Masukkan parameter keuangan Anda di bawah ini.")
    
    if tipe_kalkulator == "Tabungan":
        st.subheader("Parameter Tabungan")
        input_awal = st.number_input("Saldo Awal (Rp)", min_value=0.0, value=1000000.0, step=100000.0)
        input_rutin = st.number_input("Setoran Bulanan (Rp)", min_value=0.0, value=500000.0, step=50000.0)
        input_bunga = st.number_input("Bunga Tahunan (%)", min_value=0.0, value=5.0, step=0.1)
        input_durasi = st.number_input("Durasi (Tahun)", min_value=1, value=5)
    else:
        st.subheader("Parameter Pinjaman")
        input_pokok = st.number_input("Jumlah Pinjaman (Rp)", min_value=0.0, value=100000000.0, step=1000000.0)
        input_bunga_pinjam = st.number_input("Bunga Tahunan (%)", min_value=0.0, value=9.0, step=0.1)
        input_durasi_pinjam = st.number_input("Tenor (Tahun)", min_value=1, value=10)

# Main Content (Bagian Tengah)
if tipe_kalkulator == "Tabungan":
    # --- LOGIKA TABUNGAN ---
    riwayat = hitung_tabungan(input_awal, input_rutin, input_bunga, input_durasi)
    saldo_akhir = riwayat[-1]
    total_setor = input_awal + (input_rutin * input_durasi * 12)
    total_bunga = saldo_akhir - total_setor
    
    # Scorecards
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Saldo Akhir", f"Rp {saldo_akhir:,.0f}")
    col2.metric("📈 Bunga Didapat", f"Rp {total_bunga:,.0f}")
    col3.metric("📥 Total Disetor", f"Rp {total_setor:,.0f}")
    
    # Grafik
    st.subheader(f"Proyeksi Selama {input_durasi} Tahun")
    fig = plot_grafik(riwayat, "Pertumbuhan Saldo Tabungan", "Saldo (Rp)")
    st.pyplot(fig)
    
    # Data Table & Download
    df = pd.DataFrame({'Bulan_Ke': range(len(riwayat)), 'Saldo': riwayat})
    with st.expander("Lihat Rincian Data"):
        st.dataframe(df)
        
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button(
        "📥 Download CSV", data=csv, file_name='hasil_tabungan.csv', mime='text/csv'
    )

elif tipe_kalkulator == "Pinjaman":
    # --- LOGIKA PINJAMAN ---
    sisa_utang, cicilan, hist_bunga, hist_pokok = hitung_pinjaman(input_pokok, input_bunga_pinjam, input_durasi_pinjam)
    total_bayar = cicilan * input_durasi_pinjam * 12
    total_bunga_bayar = total_bayar - input_pokok
    
    # Scorecards
    col1, col2, col3 = st.columns(3)
    col1.metric("💸 Cicilan/Bulan", f"Rp {cicilan:,.0f}")
    col2.metric("🔥 Total Bunga", f"Rp {total_bunga_bayar:,.0f}")
    col3.metric("💳 Total Pengembalian", f"Rp {total_bayar:,.0f}")
    
    # Grafik
    st.subheader(f"Amortisasi Selama {input_durasi_pinjam} Tahun")
    fig = plot_grafik(sisa_utang, "Penurunan Sisa Pokok Utang", "Sisa Utang (Rp)")
    st.pyplot(fig)
    
    # Data Table & Download
    df_pinjam = pd.DataFrame({
        'Bulan': range(len(sisa_utang)),
        'Sisa_Utang': sisa_utang,
        'Bayar_Pokok': hist_pokok,
        'Bayar_Bunga': hist_bunga
    })
    
    with st.expander("Lihat Tabel Amortisasi"):
        st.dataframe(df_pinjam)
        
    csv_pinjam = df_pinjam.to_csv(index=False).encode('utf-8')
    st.download_button(
        "📥 Download Tabel Amortisasi", data=csv_pinjam, file_name='hasil_pinjaman.csv', mime='text/csv'
    )