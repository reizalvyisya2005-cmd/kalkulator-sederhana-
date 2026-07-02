import streamlit as st
import numpy as np
import pandas as pd
import scipy.stats as stats

# Mengatur tampilan halaman web
st.set_page_config(page_title="Kalkulator Statistika", page_icon="📊")
st.title("📊 Kalkulator Statistika Sederhana")
st.write("Aplikasi web untuk menghitung statistik otomatis by Reizalvy Isya .")

# Membuat menu di bagian samping (sidebar)
menu = st.sidebar.radio("Pilih Fitur Uji:", 
                        ["1. Uji Deskriptif", 
                         "2. Uji Validitas & Reliabilitas", 
                         "3. Uji Korelasi Pearson"])

st.markdown("---")

# ==========================================
# FITUR 1: UJI DESKRIPTIF
# ==========================================
if menu == "1. Uji Deskriptif":
    st.header("Uji Deskriptif")
    st.write("Mencari nilai rata-rata, nilai tengah, dan sebaran data.")
    
    data_input = st.text_input("Masukkan rentetan data (Gunakan titik untuk desimal, pisahkan antar angka dengan koma):", 
                               placeholder="Contoh: 10, 12.5, 14, 15")
    
    if st.button("Hitung Sekarang"):
        try:
            data = [float(x.strip()) for x in data_input.split(',') if x.strip() != '']
            if len(data) > 0:
                rata_rata = np.mean(data)
                median = np.median(data)
                std_dev = np.std(data, ddof=1)
                
                st.success(f"**1. Rata-rata (Mean):** {rata_rata:.2f}")
                st.info("💡 **ARTINYA:** 'Titik pusat' kebiasaan data Anda. Jika data dibagi rata ke setiap objek, inilah nilainya.")
                
                st.success(f"**2. Nilai Tengah (Median):** {median:.2f}")
                st.info("💡 **ARTINYA:** Jika data diurutkan dari terkecil ke terbesar, ini adalah angka tepat di tengah.")
                
                st.success(f"**3. Standar Deviasi:** {std_dev:.2f}")
                st.info("💡 **ARTINYA:** Mengukur seberapa menyebar data Anda. Semakin KECIL angkanya, data semakin seragam.")
            else:
                st.warning("Data tidak boleh kosong.")
        except ValueError:
            st.error("❌ Kesalahan format. Pastikan hanya memasukkan angka dan koma.")

# ==========================================
# FITUR 2: VALIDITAS & RELIABILITAS
# ==========================================
elif menu == "2. Uji Validitas & Reliabilitas":
    st.header("Uji Validitas & Reliabilitas Kuesioner")
    st.write("Masukkan data jawaban responden. **Satu baris untuk satu responden**, pisahkan jawaban dengan koma.")
    
    data_teks = st.text_area("Masukkan Data Jawaban:", height=150,
                             placeholder="Contoh:\n4, 5, 4, 4\n5, 5, 4, 5\n3, 4, 3, 4\n(Minimal 3 baris/responden)")
    
    if st.button("Uji Kuesioner"):
        try:
            baris_raw = data_teks.strip().split('\n')
            data_bersih = []
            for baris in baris_raw:
                if baris.strip() != '':
                    angka_baris = [float(x.strip()) for x in baris.split(',') if x.strip() != '']
                    data_bersih.append(angka_baris)
            
            # Cek apakah jumlah jawaban tiap responden sama
            panjang_sama = all(len(baris) == len(data_bersih[0]) for baris in data_bersih)
            
            if len(data_bersih) < 3:
                st.error("❌ Butuh minimal 3 responden (3 baris) agar akurat.")
            elif not panjang_sama:
                st.error("❌ Jumlah jawaban tiap responden berbeda. Pastikan jumlah angkanya sama per baris.")
            else:
                df = pd.DataFrame(data_bersih)
                skor_total = df.sum(axis=1)
                
                st.subheader("1. Hasil Validitas")
                for col in df.columns:
                    r, p = stats.pearsonr(df[col], skor_total)
                    status = "✅ VALID" if p < 0.05 else "❌ TIDAK VALID"
                    st.write(f"Pertanyaan ke-{col+1}: r = {r:.3f}, p = {p:.3f} ➡️ **{status}**")
                
                st.subheader("2. Hasil Reliabilitas")
                k = df.shape[1]
                var_item = df.var(ddof=1)
                var_total = skor_total.var(ddof=1)
                alpha = (k / (k - 1)) * (1 - (var_item.sum() / var_total)) if var_total != 0 else 0
                
                st.write(f"**Nilai Cronbach's Alpha:** {alpha:.3f}")
                if alpha > 0.6:
                    st.success("✅ **KESIMPULAN:** Kuesioner Anda RELIABEL. Jawaban konsisten dan bisa dipercaya.")
                else:
                    st.error("❌ **KESIMPULAN:** Kuesioner Anda TIDAK RELIABEL. Jawaban terlalu acak.")
        except Exception as e:
            st.error("❌ Terjadi kesalahan baca. Pastikan format angka dan koma sudah benar.")

# ==========================================
# FITUR 3: KORELASI PEARSON
# ==========================================
elif menu == "3. Uji Korelasi Pearson":
    st.header("Uji Korelasi Pearson")
    st.write("Melihat apakah dua variabel memiliki hubungan sebab-akibat.")
    
    data_x = st.text_input("Data Variabel PERTAMA (X):", placeholder="Contoh: 10, 12, 14")
    data_y = st.text_input("Data Variabel KEDUA (Y):", placeholder="Contoh: 20, 24, 28")
    
    if st.button("Cek Hubungan"):
        try:
            x_arr = [float(x.strip()) for x in data_x.split(',') if x.strip() != '']
            y_arr = [float(y.strip()) for y in data_y.split(',') if y.strip() != '']
            
            if len(x_arr) != len(y_arr):
                st.error("❌ Jumlah angka pada Variabel X dan Y harus sama!")
            elif len(x_arr) < 2:
                st.error("❌ Masukkan minimal 2 pasang angka.")
            else:
                r, p = stats.pearsonr(x_arr, y_arr)
                st.write(f"**Nilai Korelasi (r):** {r:.3f}")
                st.write(f"**Nilai p-value:** {p:.3f}")
                
                st.markdown("💡 **KESIMPULAN:**")
                if p < 0.05:
                    st.success("Terdapat hubungan yang **SIGNIFIKAN** (nyata).")
                    arah = "POSITIF (Sejalan - jika X naik, Y naik)" if r > 0 else "NEGATIF (Berlawanan - jika X naik, Y turun)"
                    st.info(f"Arah hubungan: **{arah}**")
                else:
                    st.warning("**TIDAK ADA HUBUNGAN** yang meyakinkan antara kedua variabel ini. Mungkin sekadar kebetulan.")
        except Exception:
            st.error("❌ Kesalahan format angka. Cek kembali tanda koma Anda.")
