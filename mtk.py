import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import re

st.set_page_config(page_title="Security Auto-System", layout="wide", page_icon="🛡️")

st.markdown("""
<style>
    .main { background-color: #0d1117; }
    .stApp { background-color: #0d1117; color: #e6edf3; }
    h1, h2, h3 { color: #58a6ff; }
    .math-box {
        background: #161b22;
        border: 1px solid #30363d;
        border-left: 4px solid #58a6ff;
        border-radius: 6px;
        padding: 12px 16px;
        margin: 8px 0;
        font-family: 'Courier New', monospace;
        color: #79c0ff;
    }
    .concept-badge {
        display: inline-block;
        background: #1f6feb;
        color: white;
        border-radius: 12px;
        padding: 2px 10px;
        font-size: 0.75em;
        margin: 2px;
    }
</style>
""", unsafe_allow_html=True)

# --- DATABASE VIRTUAL ---
if 'db_user' not in st.session_state:
    st.session_state.db_user = None
if 'db_pass' not in st.session_state:
    st.session_state.db_pass = None
if 'percobaan' not in st.session_state:
    st.session_state.percobaan = 0

st.title("🛡️ Security Auto-System + Matematika Terapan")
st.write("Sistem Registrasi, Login Otomatis & Prediksi Keamanan Matematis — Menggunakan 8 Konsep Matematika")

# Badge konsep
st.markdown("""
<span class='concept-badge'>1. Logika</span>
<span class='concept-badge'>2. Himpunan</span>
<span class='concept-badge'>3. Kombinatorika</span>
<span class='concept-badge'>4. Boolean</span>
<span class='concept-badge'>5. SPL</span>
<span class='concept-badge'>6. Matriks</span>
<span class='concept-badge'>7. Determinan</span>
<span class='concept-badge'>8. Vektor</span>
""", unsafe_allow_html=True)

# ===================================================================
# BAGIAN 1: REGISTRASI AKUN
# ===================================================================
st.markdown("---")
st.header("📋 1. Registrasi Akun")
with st.expander("Buka untuk buat akun baru"):
    new_user = st.text_input("Buat Username:")
    new_pass = st.text_input("Buat Password:", type="password")
    if st.button("Daftar Akun"):
        if new_user and new_pass:
            st.session_state.db_user = new_user
            st.session_state.db_pass = new_pass
            st.session_state.percobaan = 0
            st.success(f"Akun **{new_user}** berhasil dibuat!")
        else:
            st.warning("Username dan password tidak boleh kosong!")

# ===================================================================
# BAGIAN 2: HIMPUNAN — Karakter Set Password
# ===================================================================
st.markdown("---")
st.header("🔢 2. Himpunan Karakter Password")
st.markdown("<div class='math-box'>Konsep: Himpunan & Operasi Union (∪)<br>"
            "Charset = Lowercase ∪ Uppercase ∪ Digit ∪ Simbol<br>"
            "Karakter digunakan = Password ∩ Charset</div>", unsafe_allow_html=True)

if st.session_state.db_pass:
    p = st.session_state.db_pass
    H_lower = set("abcdefghijklmnopqrstuvwxyz")
    H_upper = set("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    H_digit = set("0123456789")
    H_simbol = set("!@#$%^&*()_+-=[]{}|;':\",./<>?\\`~")
    H_all = H_lower | H_upper | H_digit | H_simbol   # Union semua charset

    P_chars = set(p)   # Himpunan karakter unik di password
    digunakan = P_chars & H_all  # Intersection

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Karakter Unik di Password:** `{sorted(digunakan)}`")
        st.write(f"**Pakai Lowercase (∩ H_lower):** {'✅' if P_chars & H_lower else '❌'}")
        st.write(f"**Pakai Uppercase (∩ H_upper):** {'✅' if P_chars & H_upper else '❌'}")
        st.write(f"**Pakai Digit (∩ H_digit):** {'✅' if P_chars & H_digit else '❌'}")
        st.write(f"**Pakai Simbol (∩ H_simbol):** {'✅' if P_chars & H_simbol else '❌'}")
    with col2:
        # Visualisasi Himpunan (Pie Chart)
        labels = ['Lowercase', 'Uppercase', 'Digit', 'Simbol']
        vals = [
            len(P_chars & H_lower),
            len(P_chars & H_upper),
            len(P_chars & H_digit),
            len(P_chars & H_simbol),
        ]
        non_zero = [(l, v) for l, v in zip(labels, vals) if v > 0]
        if non_zero:
            fig, ax = plt.subplots(figsize=(4, 3), facecolor='#161b22')
            ax.pie([v for _, v in non_zero], labels=[l for l, _ in non_zero],
                   autopct='%1.0f%%', colors=['#58a6ff','#3fb950','#e3b341','#f85149'],
                   textprops={'color': 'white', 'fontsize': 9})
            ax.set_title("Distribusi Jenis Karakter", color='white', fontsize=10)
            st.pyplot(fig)
            plt.close()
        else:
            st.info("Password kosong.")
else:
    st.info("Daftarkan akun terlebih dahulu.")

# ===================================================================
# BAGIAN 3: KOMBINATORIKA & ESTIMASI WAKTU RETAS
# ===================================================================
st.markdown("---")
st.header("🔑 3. Kombinatorika & Estimasi Waktu Retas")
st.markdown("<div class='math-box'>Konsep: Kombinatorika (Aturan Perkalian / Counting Principle)<br>"
            "Total Kombinasi = n^r<br>"
            "n = ukuran charset yang digunakan, r = panjang password<br>"
            "Waktu Retas = Total Kombinasi / Kecepatan Serangan</div>", unsafe_allow_html=True)

if st.session_state.db_pass:
    p = st.session_state.db_pass
    r = len(p)
    n = 0
    if re.search(r"[a-z]", p): n += 26
    if re.search(r"[A-Z]", p): n += 26
    if re.search(r"[0-9]", p): n += 10
    if re.search(r"\W", p): n += 32

    total_kombinasi = n ** r
    detik_retas = total_kombinasi / 1_000_000_000  # 1 miliar percobaan/detik

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Panjang Password (r)", r)
        st.metric("Ukuran Charset (n)", n)
        st.metric("Total Kombinasi (n^r)", f"{total_kombinasi:.2e}")
        if r < 8 or n < 30:
            st.error("KEKUATAN: LEMAH 🛑")
        elif r >= 12 and n > 60:
            st.success("KEKUATAN: SANGAT KUAT 💪")
        else:
            st.warning("KEKUATAN: SEDANG ⚠️")

    with col2:
        st.subheader("⏳ Estimasi Waktu Retas (Brute-Force)")
        if detik_retas < 1:
            st.error("Sangat Instan (< 1 detik) ⚡")
        elif detik_retas < 60:
            st.error(f"~{detik_retas:.2f} detik")
        elif detik_retas < 3600:
            st.warning(f"~{detik_retas/60:.2f} menit")
        elif detik_retas < 86400:
            st.warning(f"~{detik_retas/3600:.2f} jam")
        elif detik_retas < 31536000:
            st.info(f"~{detik_retas/86400:.2f} hari")
        else:
            st.success(f"~{detik_retas/31536000:.2e} tahun 🔒 (Sangat Aman)")

    # Grafik: Kombinasi vs Panjang Password
    r_range = range(4, 20)
    kombinasi_vals = [n ** ri for ri in r_range]
    fig, ax = plt.subplots(figsize=(7, 3), facecolor='#161b22')
    ax.set_facecolor('#0d1117')
    ax.semilogy(list(r_range), kombinasi_vals, color='#58a6ff', linewidth=2.5, marker='o', markersize=4)
    ax.axvline(x=r, color='#f85149', linestyle='--', label=f'Password kamu (r={r})')
    ax.set_xlabel("Panjang Password (r)", color='#8b949e')
    ax.set_ylabel("Total Kombinasi (log)", color='#8b949e')
    ax.set_title(f"Kombinasi vs Panjang Password (n={n})", color='white')
    ax.tick_params(colors='#8b949e')
    ax.legend(facecolor='#161b22', labelcolor='white', fontsize=8)
    for spine in ax.spines.values(): spine.set_edgecolor('#30363d')
    st.pyplot(fig)
    plt.close()
else:
    st.info("Daftarkan akun untuk melihat analisis kombinatorika.")

# ===================================================================
# BAGIAN 4: FUNGSI BOOLEAN — Validasi Login
# ===================================================================
st.markdown("---")
st.header("🔁 4. Fungsi Boolean — Keputusan Akses")
st.markdown("<div class='math-box'>Konsep: Aljabar Boolean (3 Variabel)<br>"
            "U = Username benar, P = Password benar, T = Tidak terkunci (percobaan < 3)<br>"
            "C (Akses Diterima) = U ∧ P ∧ T<br>"
            "B (Blokir) = ¬T ∨ (percobaan ≥ 3)<br>"
            "Penyederhanaan: C = U·P·T, ¬C = ¬U + ¬P + ¬T</div>", unsafe_allow_html=True)

if st.session_state.db_user:
    T = st.session_state.percobaan < 3
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**T (Tidak Terkunci):** `{T}` — Percobaan gagal: {st.session_state.percobaan}/3")
    with col2:
        # Tabel kebenaran sebagian
        st.write("**Tabel Kebenaran (sebagian):**")
        truth_data = {
            "U": [1, 1, 0, 1],
            "P": [1, 0, 1, 1],
            "T": [1, 1, 1, 0],
            "C = U∧P∧T": [1, 0, 0, 0],
        }
        st.table(truth_data)

# ===================================================================
# BAGIAN 5: SPL — Scoring Keamanan
# ===================================================================
st.markdown("---")
st.header("📐 5. Sistem Persamaan Linear (SPL) — Skor Keamanan")
st.markdown("<div class='math-box'>Konsep: SPL 3 Variabel (Ax = b)<br>"
            "x₁ = skor panjang password, x₂ = skor keragaman karakter, x₃ = skor entropi<br>"
            "Persamaan bobot: 0.4x₁ + 0.35x₂ + 0.25x₃ = Skor_Total<br>"
            "Diselesaikan dengan np.linalg.solve()</div>", unsafe_allow_html=True)

if st.session_state.db_pass:
    p = st.session_state.db_pass
    r = len(p)
    n = 0
    if re.search(r"[a-z]", p): n += 26
    if re.search(r"[A-Z]", p): n += 26
    if re.search(r"[0-9]", p): n += 10
    if re.search(r"\W", p): n += 32

    # Normalisasi skor 0-100
    skor_panjang = min(r / 20 * 100, 100)
    skor_keragaman = min(n / 94 * 100, 100)
    import math
    entropi = r * math.log2(n) if n > 0 else 0
    skor_entropi = min(entropi / 100 * 100, 100)

    # SPL: Ax = b, cari kontribusi akhir
    A = np.array([
        [0.40, 0.35, 0.25],
        [1.00, 0.00, 0.00],
        [0.00, 1.00, 0.00],
    ], dtype=float)
    b = np.array([
        0.40 * skor_panjang + 0.35 * skor_keragaman + 0.25 * skor_entropi,
        skor_panjang,
        skor_keragaman,
    ])
    try:
        x = np.linalg.solve(A, b)
        skor_total = 0.40 * skor_panjang + 0.35 * skor_keragaman + 0.25 * skor_entropi
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**x₁ (Skor Panjang):** `{x[0]:.2f}`")
            st.write(f"**x₂ (Skor Keragaman):** `{x[1]:.2f}`")
            st.write(f"**x₃ (Skor Entropi):** `{skor_entropi:.2f}` bit")
            st.metric("🔐 Skor Keamanan Total", f"{skor_total:.1f} / 100")
        with col2:
            # Bar chart skor
            fig, ax = plt.subplots(figsize=(4.5, 3), facecolor='#161b22')
            ax.set_facecolor('#0d1117')
            bars = ax.bar(['Panjang', 'Keragaman', 'Entropi'], [skor_panjang, skor_keragaman, skor_entropi],
                          color=['#58a6ff', '#3fb950', '#e3b341'], width=0.5)
            ax.set_ylim(0, 110)
            ax.set_ylabel("Skor (0-100)", color='#8b949e')
            ax.set_title("Komponen Skor Keamanan", color='white')
            ax.tick_params(colors='#8b949e')
            for spine in ax.spines.values(): spine.set_edgecolor('#30363d')
            for bar in bars:
                ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                        f'{bar.get_height():.0f}', ha='center', color='white', fontsize=9)
            st.pyplot(fig)
            plt.close()
    except np.linalg.LinAlgError:
        st.error("SPL tidak memiliki solusi unik.")
else:
    st.info("Daftarkan akun untuk melihat analisis SPL.")

# ===================================================================
# BAGIAN 6 & 7: MATRIKS & DETERMINAN — Analisis Risiko
# ===================================================================
st.markdown("---")
st.header("🧮 6 & 7. Matriks & Determinan — Analisis Risiko Ancaman")
st.markdown("<div class='math-box'>Konsep: Operasi Matriks & Determinan<br>"
            "M = Matriks Bobot Ancaman (3×3)<br>"
            "det(M) ≠ 0 → Sistem ancaman memiliki solusi unik (setiap ancaman berdampak berbeda)<br>"
            "Skor Risiko = M × v (matriks × vektor faktor risiko)</div>", unsafe_allow_html=True)

# Matriks bobot ancaman: baris = jenis ancaman, kolom = faktor risiko
M = np.array([
    [0.8, 0.5, 0.3],   # Brute Force
    [0.4, 0.9, 0.6],   # Dictionary Attack
    [0.2, 0.3, 1.0],   # Phishing
], dtype=float)

if st.session_state.db_pass:
    p = st.session_state.db_pass
    r = len(p)
    n = 0
    if re.search(r"[a-z]", p): n += 26
    if re.search(r"[A-Z]", p): n += 26
    if re.search(r"[0-9]", p): n += 10
    if re.search(r"\W", p): n += 32

    # Vektor faktor risiko: [kelemahan_panjang, kelemahan_charset, faktor_umum]
    v = np.array([
        max(0, 1 - r / 16),
        max(0, 1 - n / 94),
        0.5,
    ])

    skor_risiko = M @ v  # Matriks × Vektor
    det_M = np.linalg.det(M)

    col1, col2 = st.columns(2)
    with col1:
        st.write("**Matriks Bobot Ancaman (M 3×3):**")
        df_M = {' ': ['Brute Force', 'Dictionary', 'Phishing'],
                'Panjang': M[:,0], 'Charset': M[:,1], 'Umum': M[:,2]}
        st.table(df_M)
        st.write(f"**det(M) = `{det_M:.4f}`**")
        if abs(det_M) > 0.001:
            st.success("det(M) ≠ 0 → Matriks invertible, setiap ancaman berdampak unik ✅")
        else:
            st.warning("det(M) ≈ 0 → Ancaman saling bergantung (sistem tidak independen)")

    with col2:
        st.write("**Skor Risiko per Ancaman (M × v):**")
        ancaman = ['Brute Force', 'Dictionary', 'Phishing']
        fig, ax = plt.subplots(figsize=(4.5, 3), facecolor='#161b22')
        ax.set_facecolor('#0d1117')
        colors = ['#f85149', '#e3b341', '#58a6ff']
        bars = ax.barh(ancaman, skor_risiko, color=colors)
        ax.set_xlim(0, 1.5)
        ax.set_xlabel("Skor Risiko", color='#8b949e')
        ax.set_title("Risiko Ancaman (M × v)", color='white')
        ax.tick_params(colors='#8b949e')
        for spine in ax.spines.values(): spine.set_edgecolor('#30363d')
        for bar, val in zip(bars, skor_risiko):
            ax.text(val + 0.02, bar.get_y() + bar.get_height()/2,
                    f'{val:.3f}', va='center', color='white', fontsize=9)
        st.pyplot(fig)
        plt.close()
else:
    st.info("Daftarkan akun untuk melihat analisis matriks.")

# ===================================================================
# BAGIAN 8: VEKTOR — Similarity Password
# ===================================================================
st.markdown("---")
st.header("📡 8. Vektor — Kemiripan Password (Cosine Similarity)")
st.markdown("<div class='math-box'>Konsep: Vektor & Cosine Similarity<br>"
            "Setiap password direpresentasikan sebagai vektor fitur 4-dimensi<br>"
            "v = [panjang, ada_huruf, ada_angka, ada_simbol]<br>"
            "Similarity(A,B) = (A·B) / (|A| × |B|)<br>"
            "Nilai mendekati 1 = password sangat mirip (berbahaya!)</div>", unsafe_allow_html=True)

def password_vector(pwd):
    return np.array([
        len(pwd) / 20,
        1 if re.search(r"[a-zA-Z]", pwd) else 0,
        1 if re.search(r"[0-9]", pwd) else 0,
        1 if re.search(r"\W", pwd) else 0,
    ], dtype=float)

def cosine_similarity(a, b):
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

st.write("Bandingkan password kamu dengan password umum (lemah):")
col1, col2 = st.columns(2)
with col1:
    pass_pembanding = st.text_input("Masukkan password pembanding:", value="password123")

if st.session_state.db_pass and pass_pembanding:
    v_my = password_vector(st.session_state.db_pass)
    v_cmp = password_vector(pass_pembanding)
    sim = cosine_similarity(v_my, v_cmp)
    mag_my = np.linalg.norm(v_my)
    mag_cmp = np.linalg.norm(v_cmp)

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Vektor password kamu:** `{np.round(v_my, 3)}`")
        st.write(f"**|v_kamu| (Magnitude):** `{mag_my:.4f}`")
        st.write(f"**Vektor pembanding:** `{np.round(v_cmp, 3)}`")
        st.write(f"**|v_pembanding| (Magnitude):** `{mag_cmp:.4f}`")
        st.metric("Cosine Similarity", f"{sim:.4f}")
        if sim > 0.95:
            st.error("⚠️ Sangat mirip! Password berisiko tinggi.")
        elif sim > 0.7:
            st.warning("Cukup mirip. Pertimbangkan ganti password.")
        else:
            st.success("Password cukup berbeda. Bagus! ✅")
    with col2:
        # Radar/vektor chart
        labels = ['Panjang', 'Huruf', 'Angka', 'Simbol']
        x = np.arange(len(labels))
        width = 0.35
        fig, ax = plt.subplots(figsize=(5, 3.5), facecolor='#161b22')
        ax.set_facecolor('#0d1117')
        ax.bar(x - width/2, v_my, width, label='Password Kamu', color='#58a6ff', alpha=0.85)
        ax.bar(x + width/2, v_cmp, width, label='Pembanding', color='#f85149', alpha=0.85)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, color='#8b949e')
        ax.set_ylabel("Nilai Fitur", color='#8b949e')
        ax.set_title(f"Vektor Fitur (Similarity={sim:.3f})", color='white')
        ax.tick_params(colors='#8b949e')
        ax.legend(facecolor='#161b22', labelcolor='white', fontsize=8)
        for spine in ax.spines.values(): spine.set_edgecolor('#30363d')
        st.pyplot(fig)
        plt.close()

# ===================================================================
# BAGIAN 9: LOGIKA — Login (aturan kompleks)
# ===================================================================
st.markdown("---")
st.header("🔐 9. Simulasi Login (Logika Kompleks + Boolean)")
st.markdown("<div class='math-box'>Konsep: Logika Multi-Level & Boolean<br>"
            "U = username_cocok, P = password_cocok, T = tidak_terkunci (percobaan < 3)<br>"
            "Akses DITERIMA ⟺ C = U ∧ P ∧ T = 1<br>"
            "Akses DITOLAK ⟺ ¬C = ¬U ∨ ¬P ∨ ¬T = 1<br>"
            "Blokir Permanen ⟺ T = 0 (percobaan ≥ 3)</div>", unsafe_allow_html=True)

if st.session_state.db_user:
    st.write(f"Akun: **{st.session_state.db_user}** | Gagal login: **{st.session_state.percobaan}/3**")
    in_user = st.text_input("Username Login:")
    in_pass = st.text_input("Password Login:", type="password", key="login_input")

    T = st.session_state.percobaan < 3
    U = in_user == st.session_state.db_user if in_user else False
    P = in_pass == st.session_state.db_pass if in_pass else False
    C = U and P and T

    # Tampilkan evaluasi boolean
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**T (Tidak Terkunci):** `{int(T)}`")
        st.write(f"**U (Username Cocok):** `{int(U)}`")
        st.write(f"**P (Password Cocok):** `{int(P)}`")
        st.write(f"**C = U∧P∧T:** `{int(C)}`")

    if st.button("🔑 Masuk"):
        if not T:
            st.error("🚫 AKSES DIBLOKIR! (T=0) Terlalu banyak percobaan gagal.")
        elif C:
            st.success("✅ AKSES DITERIMA! (C=1) Selamat datang.")
            st.session_state.percobaan = 0
        else:
            st.session_state.percobaan += 1
            sisa = 3 - st.session_state.percobaan
            st.error(f"❌ Gagal! ¬C=1. Sisa kesempatan: {sisa}")
            if sisa == 0:
                st.error("🔒 Akun dikunci!")
            st.rerun()
else:
    st.info("Daftarkan akun di Bagian 1 terlebih dahulu.")

# ===================================================================
# RINGKASAN KONSEP MATEMATIKA
# ===================================================================
st.markdown("---")
st.header("📚 Ringkasan Konsep Matematika Terapan")
konsep_list = [
    ("1. Logika", "Aturan keputusan multi-level: C = U ∧ P ∧ T, blokir jika T=0, pengecekan 3 kondisi paralel"),
    ("2. Himpunan", "Charset = Lowercase ∪ Uppercase ∪ Digit ∪ Simbol; karakter digunakan = P ∩ Charset"),
    ("3. Kombinatorika", "Total kombinasi = n^r; n=charset size, r=panjang; waktu retas = n^r / kecepatan"),
    ("4. Boolean", "Fungsi 3 variabel C=U·P·T; tabel kebenaran; penyederhanaan: ¬C = ¬U+¬P+¬T"),
    ("5. SPL", "Sistem 3×3 Ax=b; skor=0.4x₁+0.35x₂+0.25x₃; diselesaikan numpy.linalg.solve"),
    ("6. Matriks", "M 3×3 bobot ancaman; Skor Risiko = M × v (matriks-vektor multiplication)"),
    ("7. Determinan", "det(M) dihitung untuk memverifikasi solusi unik sistem ancaman"),
    ("8. Vektor", "Password → vektor 4-dimensi; Cosine Similarity = (A·B)/(|A||B|)"),
]
for nama, deskripsi in konsep_list:
    st.markdown(f"**{nama}**: {deskripsi}")

st.markdown("---")
if st.button("🗑️ Hapus Semua Data"):
    st.session_state.clear()
    st.rerun()