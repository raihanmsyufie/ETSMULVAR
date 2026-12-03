"""Bangun web/konten.js Panduan Remidi ETS dari hasil.json. Angka tidak diketik tangan."""
import json

H = json.load(open("hasil.json"))
A, AS, B, BS, C, D = H["A"], H["A_sus"], H["B"], H["B_sus"], H["C"], H["D"]


# ---------- format ----------
def n(x, k=3):
    return ("−" if x < 0 else "") + f"{abs(x):.{k}f}".replace(".", ",")


def xn(x, k=3):
    return ("-" if x < 0 else "") + f"{abs(x):.{k}f}"


def sp(x, k=3):  # angka gaya output SPSS (titik, tanpa nol depan untuk |x|<1 pada sig)
    return f"{x:.{k}f}"


def sig(x):
    return ".000" if x < 0.0005 else f"{x:.3f}"[1:] if x < 1 else "1.000"


def mk(t): return f'<span class="mark">{t}</span>'


def L(s, **kw):
    for k, v in kw.items():
        s = s.replace("«" + k + "»", str(v))
    return s


def cell(v, f=None, k=None, **kw):
    c = {"v": v}
    if f: c["f"] = f
    if k: c["k"] = k
    c.update(kw)
    return c


def T(*b): return list(b)
def teks(h): return {"t": "teks", "html": h}
def kartu(j, h, kelas=""): return {"t": "kartu", "judul": j, "html": h, "kelas": kelas}
def catat(h): return kartu("Yang dicatat di lembar jawaban", h, "catat")
def jebak(*li): return kartu("Jebakan", "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>", "jebak")
def ul(*li): return "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"


def tabel(head, rows, judul=None, sorot=None, kiri=None):
    b = {"t": "tabel", "head": head, "rows": rows}
    if judul: b["judul"] = judul
    if sorot: b["sorot"] = sorot
    if kiri: b["kiri"] = kiri
    return b


def rumus(tex, ket=None, judul=None):
    b = {"t": "rumus", "tex": tex}
    if ket: b["ket"] = ket
    if judul: b["judul"] = judul
    return b


def uji(baris, judul="Pengujian lengkap"): return {"t": "uji", "judul": judul, "baris": baris}
def latihan(*soal, judul=None): return {"t": "latihan", "soal": list(soal), **({"judul": judul} if judul else {})}
def q(soal, kunci, jw, tol=0.01, unit=""): return {"q": soal, "k": kunci, "tol": tol, "unit": unit, "jw": jw}
def kertas(h, judul=None): return {"t": "kertas", "html": h, **({"judul": judul} if judul else {})}
def kalk(langkah, judul=None, cat=None, model="fx-350ES PLUS"):
    b = {"t": "kalk", "model": model, "langkah": langkah}
    if judul: b["judul"] = judul
    if cat: b["cat"] = cat
    return b


def kk(keys, ket="", layar=None):
    d = {"k": keys, "ket": ket}
    if layar: d["layar"] = layar
    return d


def jalur(**tab): return {"t": "jalur", "tab": [{"nama": k.replace("_", " "), "blok": v} for k, v in tab.items()]}
def spss(judul, head, rows, lab=1, cat=None, baca=None):
    b = {"t": "spss", "judul": judul, "head": head, "rows": rows, "lab": lab}
    if cat: b["cat"] = cat
    if baca: b["baca"] = baca
    return b


def dialog(judul, path, baris, tombol=None):
    b = {"t": "dialog", "judul": judul, "path": path, "baris": baris}
    if tombol: b["tombol"] = tombol
    return b


def sheet(aktif, kol, baris, cat=None, tabs=None):
    return {"t": "sheet", "tabs": tabs or ["A", "B", "C Normal", "C Wilks"], "aktif": aktif, "kol": list(kol), "baris": baris, **({"cat": cat} if cat else {})}


STO = "Tombol variabel fx-350ES PLUS: A di (−), B di °'\", C di hyp, D di sin, X di ), Y di S⇔D. Simpan pakai SHIFT lalu RCL (STO), panggil pakai ALPHA."
TAB_A = "\\chi^2_{(0,05;2)}"

# =====================================================================
# PETA
# =====================================================================
peta = [{
    "id": "peta", "judul": "Remidi ETS Metode Multivariat, dari soal sampai lembar jawaban",
    "meta": "Uji vektor rata-rata, sampel berpasangan, MANOVA, dan analisis jalur. Contoh berjalan soal ETS Gasal 2026/2027 beserta versi susulannya",
    "kenapa": f"""<p>Semua soal ETS berangkat dari satu pertanyaan, yaitu {mk('<b>apakah rata-rata beberapa variabel sekaligus berbeda dari patokan, dari kondisi sebelumnya, atau antarkelompok?</b>')}
    Bagian A membandingkan satu sampel dengan spesifikasi. Bagian B membandingkan kondisi sebelum dan sesudah pada orang yang sama. Bagian C membandingkan tiga kelompok.
    Bagian D tidak menguji rata-rata, tetapi membaca diagram hubungan antarvariabel laten. Bagian A dan B cukup dikerjakan dengan kertas dan kalkulator karena angkanya kecil,
    sedangkan Bagian C membutuhkan SPSS karena datanya 45 baris dan 3 variabel.</p>""",
    "blok": T(
        {"t": "alur", "item": [
            {"b": "A. Satu populasi", "isi": "Batch kopi dibandingkan dengan spesifikasi 250 gram dan kadar air 4%.", "small": "Kertas dan kalkulator, Excel buat cek"},
            {"b": "B. Berpasangan", "isi": "Kinerja 10 sales sebelum dan sesudah pelatihan diubah jadi selisih.", "small": "Kalkulator mode STAT, Excel, atau SPSS"},
            {"b": "C. MANOVA", "isi": "Tiga tata letak toko dibandingkan pada penjualan, transaksi, dan lama kunjungan.", "small": "SPSS, jawaban ditulis di kertas"},
            {"b": "D. Analisis jalur", "isi": "Diagram kepuasan dan loyalitas pelanggan KopiRindu dibaca dan dinilai.", "small": "Kertas"},
        ]},
        tabel(["Bagian", "Soal", "Bentuk data", "Poin", "Alat utama"], [
            ["A", "1 interpretasi, 2 uji, 3 selang", "x̄ dan S sudah jadi", "20", "Kertas, kalkulator"],
            ["B", "1 vektor selisih, 2 uji T², 3 uji t, 4 selang", "Data 10 pasangan", "40", "Kalkulator STAT, Excel, SPSS"],
            ["C", "1 model, 2 asumsi, 3 MANOVA, 4 perbandingan berganda, 5 saran", "Data 45 toko", "40", "SPSS"],
            ["D", "1 pengaruh langsung, 2 tidak langsung, 3 validitas", "Diagram dan loading", "20", "Kertas"],
        ], judul="Isi ETS dan bobotnya", kiri=[1, 2]),
        kartu("Cara pakai halaman ini", ul(
            "Beberapa langkah punya tombol jalur <b>Kertas</b>, <b>Kalkulator</b>, <b>Excel</b>, dan <b>SPSS</b>. Isinya soal yang sama lewat alat yang berbeda, dan hasilnya harus sama. Pilihan jalur diingat di langkah berikutnya.",
            "Kotak bergaris berisi apa yang ditulis di lembar jawaban, urutannya mengikuti pembahasan dosen.",
            "Tombol kalkulator ditulis per tekan. Kotak abu gelap tombol fungsi, krem tombol angka, kuning SHIFT, merah ALPHA. Teks dalam kotak polos berarti diketik sebagai angka.",
            "Sel bertanda titik biru di tiruan Excel bisa diklik untuk melihat rumusnya. Saklar <b>Tampilkan rumus</b> menampilkan semua rumus sekaligus, saklar <b>Koma / Titik koma</b> menyesuaikan pemisah argumen Excel.",
            "Angka di tiruan Excel dan SPSS ditulis dengan desimal titik seperti di layar. Angka di teks dan lembar jawaban ditulis dengan desimal koma.",
        )),
        kartu("Format jawaban yang dipakai dosen", "<p>Setiap uji hipotesis di pembahasan dosen ditulis dengan urutan yang sama, dan urutan ini dipakai di semua langkah panduan.</p>"),
        tabel(["Urutan", "Isi"], [["1. Hipotesis", "H0 dan H1 dalam notasi, plus arti dalam kalimat"], ["2. Taraf signifikansi", "α = 0,05 kecuali soal menyebut lain"],
            ["3. Statistik uji", "Rumus, substitusi angka, hasil"], ["4. Daerah kritis", "Tolak H0 jika statistik hitung lebih dari nilai tabel, atau p-value kurang dari α"],
            ["5. Keputusan", "Bandingkan angka hitung dan tabel"], ["6. Kesimpulan", "Kalimat dalam konteks soal, sebut variabelnya"]], kiri=[1]),
        kartu("Soal kalkulator", f"""<p>Panduan ini dibangun dengan <b>Casio fx-350ES PLUS</b>. Kalkulator ini tidak punya mode matriks, jadi invers dan determinan 2×2 dikerjakan dengan rumus,
        dibantu memori variabel A sampai F, X, Y, dan tombol CALC. Mode STAT dipakai untuk menghitung rata-rata, simpangan baku, dan korelasi data berpasangan.
        Matriks 3×3 di Bagian C tidak perlu dihitung tangan karena dikerjakan di SPSS. Kalau meminjam <b>fx-991EX</b>, mode Matrix (MENU 4) bisa langsung menghitung invers,
        tetapi cara fx-350ES PLUS tetap cukup untuk semua soal ETS.</p>"""),
    )},
]

# =====================================================================
# BABAK 1 BEKAL DASAR
# =====================================================================
S = A["S"]; inv = A["inv"]; dif = A["dif"]
b1 = []
b1.append({
    "id": "dasar-baca", "judul": "Membaca vektor rata-rata dan matriks kovarians",
    "meta": "Soal A1, 5 poin. Angka contoh dari batch kopi PT Maju Bersama, n = 12",
    "kenapa": f"""<p>Sebelum menguji apa pun, soal biasanya minta interpretasi angka ringkasan. Vektor rata-rata x̄ berisi rata-rata tiap variabel, dan matriks kovarians S berisi
    varians di diagonal serta kovarians di luar diagonal. {mk('Diagonal S itu varians, bukan simpangan baku')}, jadi untuk bicara dalam satuan asli perlu diakarkan dulu.</p>""",
    "blok": T(
        rumus(L(r"\bar{\mathbf x}=\begin{bmatrix}«x1»\\«x2»\end{bmatrix},\quad \mathbf S=\begin{bmatrix}«s11»&«s12»\\«s12»&«s22»\end{bmatrix},\quad r_{12}=\frac{s_{12}}{\sqrt{s_{11}\,s_{22}}}",
                x1=n(A["xbar"][0], 2), x2=n(A["xbar"][1], 2), s11=n(S[0][0]), s12=n(S[0][1]), s22=n(S[1][1])),
              ket=[(r"s_{jj}", "varians variabel ke-j"), (r"s_{12}", "kovarians berat bersih dan kadar air"), (r"r_{12}", "korelasi, kekuatan hubungan pada skala −1 sampai 1")]),
        tabel(["Yang dibaca", "Angka", "Artinya"], [
            ["x̄₁ berat bersih", "249,10 gram", "0,90 gram di bawah spesifikasi 250 gram"],
            ["x̄₂ kadar air", "4,31%", "0,31 poin persen di atas spesifikasi 4,0%"],
            ["s₁₁ dan √s₁₁", f"{n(S[0][0])} dan {n(A['sd'][0])} gram", "Berat bersih antarkemasan rata-rata menyimpang sekitar 1,36 gram"],
            ["s₂₂ dan √s₂₂", f"{n(S[1][1])} dan {n(A['sd'][1])}%", "Kadar air antarkemasan menyimpang sekitar 0,26 poin persen"],
            ["s₁₂", n(S[0][1]), "Positif, kemasan yang lebih berat cenderung kadar airnya lebih tinggi"],
            ["r₁₂", n(A["r12"]), "Hubungan positif yang cukup kuat"],
        ], kiri=[2]),
        kertas(f"""<p>Diketahui n = 12, p = 2, X₁ = berat bersih (gram), X₂ = kadar air (%), μ₀ = (250; 4,0)ᵀ.</p>
        <p><b>Vektor rata-rata.</b> Rata-rata berat bersih 12 kemasan sampel 249,10 gram, sedikit di bawah spesifikasi 250 gram (selisih −0,90 gram).
        Rata-rata kadar air 4,31%, di atas spesifikasi 4,0% (selisih +0,31 poin persen).</p>
        <p><b>Matriks kovarians.</b> s₁₁ = 1,858 adalah varians berat bersih, simpangan bakunya √1,858 = 1,363 gram. s₂₂ = 0,066 adalah varians kadar air,
        simpangan bakunya √0,066 = 0,257%. s₁₂ = 0,262 &gt; 0 berarti kemasan yang lebih berat cenderung memiliki kadar air lebih tinggi.</p>"""),
        jebak("Menulis 1,858 gram sebagai simpangan baku. Satuan varians adalah gram kuadrat.",
              "Menyimpulkan hubungan kuat dari besar kovarians. Kovarians tergantung satuan, kekuatan dibaca dari korelasi.",
              "Lupa menyebut arah selisih terhadap spesifikasi (di bawah atau di atas)."),
        latihan(q("Versi susulan memakai s₁₁ = 1,868. Berapa simpangan baku berat bersih (gram)?", 1.367, "√1,868 = 1,367 gram.", 0.002),
                q("Versi susulan memakai s₂₂ = 0,076 dan s₁₂ = 0,262. Berapa korelasi r₁₂?", 0.262 / (1.868 * 0.076) ** .5, f"r₁₂ = 0,262 / √(1,868 × 0,076) = {n(0.262 / (1.868 * 0.076) ** .5)}.", 0.003)),
    )})

b1.append({
    "id": "dasar-invers", "judul": "Determinan dan invers matriks 2×2",
    "meta": "Dipakai di Bagian A dan B. Tanpa mode matriks, cukup satu rumus",
    "kenapa": f"""<p>Statistik χ² dan T² membutuhkan invers matriks kovarians. Untuk matriks 2×2 inversnya punya pola tetap, yaitu {mk('diagonal ditukar, luar diagonal diberi tanda minus, lalu semua dibagi determinan')}.
    Pola ini yang membuat fx-350ES PLUS tetap cukup walaupun tidak punya mode matriks.</p>""",
    "blok": T(
        rumus(r"\mathbf S=\begin{bmatrix}a&b\\b&c\end{bmatrix}\;\Rightarrow\;|\mathbf S|=ac-b^2,\qquad \mathbf S^{-1}=\frac{1}{ac-b^2}\begin{bmatrix}c&-b\\-b&a\end{bmatrix}",
              ket=[("a,\\ c", "varians di diagonal"), ("b", "kovarians")]),
        jalur(
            Kertas=[kertas(L(r"""<p>\[|\boldsymbol\Sigma|=(«a»)(«c»)-(«b»)^2=«ac»-«b2»=«det»\]</p>
            <p>\[\boldsymbol\Sigma^{-1}=\frac{1}{«det»}\begin{bmatrix}«c»&-«b»\\-«b»&«a»\end{bmatrix}=\begin{bmatrix}«i11»&«i12»\\«i12»&«i22»\end{bmatrix}\]</p>""",
                a=n(S[0][0]), b=n(S[0][1]), c=n(S[1][1]), ac=n(S[0][0] * S[1][1], 6), b2=n(S[0][1] ** 2, 6), det=n(A["det"], 6),
                i11=n(inv[0][0], 4), i12=n(inv[0][1], 4), i22=n(inv[1][1], 4)))],
            Kalkulator=[kalk([
                kk(["MODE", "1"], "Masuk mode COMP (hitung biasa)."),
                kk([["1.858"], "SHIFT", "RCL", "(−)"], "Simpan s₁₁ ke A.", "1.858→A"),
                kk([["0.262"], "SHIFT", "RCL", "°'\""], "Simpan s₁₂ ke B.", "0.262→B"),
                kk([["0.066"], "SHIFT", "RCL", "hyp"], "Simpan s₂₂ ke C.", "0.066→C"),
                kk(["ALPHA", "(−)", "×", "ALPHA", "hyp", "−", "ALPHA", "°'\"", "x²", "=", "SHIFT", "RCL", "sin"], "Hitung AC − B², simpan ke D.", n(A["det"], 6).replace(",", ".") + "→D"),
                kk(["ALPHA", "hyp", "÷", "ALPHA", "sin", "="], "Elemen (1,1) invers.", xn(inv[0][0], 4)),
                kk(["(−)", "ALPHA", "°'\"", "÷", "ALPHA", "sin", "="], "Elemen (1,2) dan (2,1).", xn(inv[0][1], 4)),
                kk(["ALPHA", "(−)", "÷", "ALPHA", "sin", "="], "Elemen (2,2).", xn(inv[1][1], 4)),
            ], judul="invers Σ Bagian A", cat=STO),
                kalk([kk(["MENU", "4"], "Masuk Matrix, pilih MatA ukuran 2×2, isi 1.858, 0.262, 0.262, 0.066."),
                      kk(["OPTN", "MatA", "x⁻¹", "="], "Invers langsung keluar. Determinan lewat OPTN lalu Determinant.")], model="fx-991EX (alternatif)")],
            Excel=[sheet("A", "BCDE", [
                [7, cell("Σ (diketahui)", tx=1, b=1), cell("1.858", hl=1), cell("0.262", hl=1)],
                [8, "", cell("0.262", hl=1), cell("0.066", hl=1)],
                [10, cell("|Σ|", tx=1, b=1), cell(xn(A["det"], 6), f="=MDETERM(C7:D8)", k="Determinan 2×2. Hasilnya sama dengan C7*D8-D7^2.")],
                [11, cell("Σ⁻¹", tx=1, b=1), cell(xn(inv[0][0], 4), f="=MINVERSE(C7:D8)", k="Blok C11:D12, ketik rumusnya, lalu Ctrl+Shift+Enter (Excel 365 cukup Enter)."), cell(xn(inv[0][1], 4), f="=MINVERSE(C7:D8)", d=1)],
                [12, "", cell(xn(inv[1][0], 4), f="=MINVERSE(C7:D8)", d=1), cell(xn(inv[1][1], 4), f="=MINVERSE(C7:D8)", d=1)],
            ], cat="MINVERSE mengisi satu blok sekaligus. Sel yang diarsir hijau ikut terisi dari rumus di C11.")],
        ),
        jebak("Lupa mengkuadratkan b di determinan.", "Lupa tanda minus di luar diagonal invers.",
              "Membulatkan determinan terlalu cepat. Simpan di memori D supaya semua elemen invers memakai angka penuh."),
        latihan(q("Versi susulan Σ = [1,868 0,262; 0,262 0,076]. Berapa |Σ|?", AS["det"], f"|Σ| = 1,868 × 0,076 − 0,262² = {n(AS['det'], 6)}.", 0.0002),
                q("Lanjutan, berapa elemen (1,1) dari Σ⁻¹?", AS["inv"][0][0], f"0,076 / {n(AS['det'], 6)} = {n(AS['inv'][0][0], 4)}.", 0.002)),
    )})

b1.append({
    "id": "dasar-kuadrat", "judul": "Bentuk kuadrat dan tombol CALC",
    "meta": "Jantung statistik χ² dan T². Ketik sekali, pakai berulang",
    "kenapa": f"""<p>Statistik χ² dan T² sama-sama berisi bentuk kuadrat (x̄ − μ₀)ᵀS⁻¹(x̄ − μ₀). Untuk dua variabel bentuk ini bisa dijabarkan jadi tiga suku, yaitu
    {mk('suku kuadrat variabel 1, dua kali suku silang, dan suku kuadrat variabel 2')}. Penjabaran ini yang ditulis dosen di pembahasan, dan di kalkulator cukup diketik satu kali.</p>""",
    "blok": T(
        rumus(r"\mathbf d^{T}\mathbf S^{-1}\mathbf d=s^{11}d_1^2+2s^{12}d_1d_2+s^{22}d_2^2=\frac{c\,d_1^2-2b\,d_1d_2+a\,d_2^2}{ac-b^2}",
              ket=[(r"\mathbf d", "vektor selisih x̄ − μ₀ (atau d̄ di Bagian B)"), (r"s^{jk}", "elemen invers, ditulis superskrip supaya beda dari elemen S")]),
        jalur(
            Kertas=[kertas(L(r"""<p>\[\bar{\mathbf x}-\boldsymbol\mu_0=\begin{bmatrix}249{,}10-250\\4{,}31-4{,}0\end{bmatrix}=\begin{bmatrix}-0{,}90\\0{,}31\end{bmatrix}\]</p>
            <p>\[\begin{aligned}(\bar{\mathbf x}-\boldsymbol\mu_0)^T\boldsymbol\Sigma^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)&=«i11»(-0{,}90)^2+2(«i12»)(-0{,}90)(0{,}31)+«i22»(0{,}31)^2\\&=«s1»+«s2»+«s3»=«q»\end{aligned}\]</p>""",
                i11=n(inv[0][0], 4), i12=n(inv[0][1], 4), i22=n(inv[1][1], 4), s1=n(A["suku"][0], 4), s2=n(A["suku"][1], 4), s3=n(A["suku"][2], 4), q=n(A["q"], 4)))],
            Kalkulator=[kalk([
                kk([["−0.9"], "SHIFT", "RCL", ")"], "Simpan d₁ ke X.", "-0.9→X"),
                kk([["0.31"], "SHIFT", "RCL", "S⇔D"], "Simpan d₂ ke Y.", "0.31→Y"),
                kk([["12(CX²−2BXY+AY²)÷(AC−B²)"]], "Ketik rumus ini dengan ALPHA untuk tiap huruf. Angka 12 adalah n."),
                kk(["CALC"], "Kalkulator menanyakan C?, X?, B?, Y?, A? satu per satu. Tekan = untuk memakai isi memori, atau ketik angka baru lalu =."),
                kk(["="], "Hasil akhir χ² hitung.", xn(A["chi"], 4)),
            ], judul="χ² Bagian A", cat="Rumus tetap tersimpan di layar. Untuk soal susulan cukup tekan CALC lagi dan isi angka baru, tidak perlu mengetik ulang."
                + " Kalau hanya ingin bentuk kuadratnya, hapus angka 12 di depan.")],
            Excel=[sheet("A", "BCD", [
                [14, cell("x̄ − μ₀", tx=1, b=1), cell("-0.9", f="=C5-C4", k="Baris 4 berisi μ₀, baris 5 berisi x̄."), cell("0.31", f="=D5-D4")],
                [16, cell("Bentuk kuadrat", tx=1, b=1), cell(xn(A["q"], 4), f="=MMULT(MMULT(C14:D14,C11:D12),TRANSPOSE(C14:D14))", k="Baris × matriks × kolom. Hasil satu angka.")],
                [17, cell("χ² hitung", tx=1, b=1), cell(xn(A["chi"], 3), f="=C3*C16", k="C3 berisi n = 12.", hl=1)],
            ])],
        ),
        latihan(q("Versi susulan, d = (−0,90; 0,41), Σ⁻¹ = [1,0365 −3,5732; −3,5732 25,4760]. Berapa bentuk kuadratnya?", AS["q"], f"0,8396 + 2,6370 + 4,2825 = {n(AS['q'], 4)}.", 0.003)),
    )})

b1.append({
    "id": "dasar-tabel", "judul": "Nilai tabel χ², F, t, dan q",
    "meta": "Buku tabel boleh dibawa, Excel boleh dibuka. Dua-duanya harus menghasilkan angka yang sama",
    "kenapa": f"""<p>Setiap keputusan uji membandingkan statistik hitung dengan nilai tabel. Yang sering salah bukan cara membaca tabelnya,
    tetapi {mk('derajat bebasnya')}. Tabel di bawah merangkum semua nilai tabel yang muncul di ETS.</p>""",
    "blok": T(
        tabel(["Dipakai di", "Nilai tabel", "Derajat bebas", "Excel", "Hasil"], [
            ["A uji χ²", "χ²(0,05; p)", "p = 2", "<code>=CHISQ.INV.RT(0.05,2)</code>", n(A["chi_tab"])],
            ["A kalau pakai T²", "F(0,05; p; n−p)", "2 dan 10", "<code>=F.INV.RT(0.05,2,10)</code>", n(A["F_tab"])],
            ["B uji T²", "F(0,05; p; n−p)", "2 dan 8", "<code>=F.INV.RT(0.05,2,8)</code>", n(B["Ftab"])],
            ["B uji t", "t(0,025; n−1)", "9", "<code>=T.INV.2T(0.05,9)</code>", n(B["ttab"])],
            ["C Wilks", "F(0,05; 2p; 2(N−p−2))", "6 dan 80", "<code>=F.INV.RT(0.05,6,80)</code>", n(C["mv"]["F_tab_wilks"])],
            ["C Box's M", "F(0,05; df₁; df₂)", "12 dan 8548,6", "<code>=F.INV.RT(0.05,12,8548.6)</code>", n(C["box"]["Ftab"])],
            ["C normal multivariat", "χ²(0,5; p)", "p = 3", "<code>=CHISQ.INV(0.5,3)</code>", n(C["nm"]["chi50"])],
            ["C outlier", "χ²(0,001; p)", "p = 3", "<code>=CHISQ.INV.RT(0.001,3)</code>", n(C["nm"]["out_tab"])],
            ["C Tukey", "q(0,05; k; N−k)", "3 dan 42", "buku tabel studentized range", n(C["uni"][0]["qcrit"])],
        ], kiri=[0]),
        kartu("Membaca buku tabel", ul("Tabel χ² dan F di buku tabel ITS disusun per α. Pastikan halaman α = 0,05 sebelum mencari baris dan kolom.",
                                         "Tabel F, kolom = df pembilang (df₁), baris = df penyebut (df₂). Kalau df₂ tidak ada di tabel (misal 8548,6), pakai baris ∞ atau df terbesar.",
                                         "Tabel t dua arah dengan α = 0,05 sama dengan kolom 0,025 di tabel satu arah.",
                                         "Tabel q (studentized range) dibaca dengan k = jumlah kelompok dan df = N − k. Untuk df 42 yang tidak tercantum, ambil df 40 sebagai pendekatan (3,44).")),
        jebak("Memakai F(0,05; 2; 10) untuk Bagian B padahal n = 10, df penyebutnya n − p = 8.", "Memakai T.INV(0.05,9) yang satu arah. Untuk uji dua arah pakai T.INV.2T.",
              "CHISQ.INV (ekor kiri) dan CHISQ.INV.RT (ekor kanan) tertukar. Untuk batas normal multivariat memang ekor kiri 0,5, untuk uji pakai .RT."),
        latihan(q("Berapa F(0,05; 2; 10)? Tulis 3 desimal.", A["F_tab"], f"F.INV.RT(0.05,2,10) = {n(A['F_tab'])}.", 0.002)),
    )})

# =====================================================================
# BABAK 2 BAGIAN A
# =====================================================================
b2 = []
b2.append({
    "id": "a-soal", "judul": "Bagian A, memilih uji yang tepat",
    "meta": "PT Maju Bersama, kopi bubuk kemasan, spesifikasi 250 gram dan kadar air 4,0%",
    "kenapa": f"""<p>Soal menyebut <i>matriks kovarians populasi diasumsikan telah diketahui</i>. Kalimat ini menentukan statistik uji. {mk('Kalau Σ diketahui, pakai χ²')}.
    Kalau Σ tidak diketahui dan diganti S sampel, pakai T² Hotelling. Pembahasan dosen menerima keduanya, karena angka statistiknya sama, yang berbeda nilai tabelnya.</p>""",
    "blok": T(
        tabel(["Kondisi di soal", "Statistik uji", "Nilai tabel", "Hasil Bagian A"], [
            ["Σ diketahui", "χ² = n(x̄ − μ₀)ᵀΣ⁻¹(x̄ − μ₀)", "χ²(α; p)", f"{n(A['chi'], 2)} lawan {n(A['chi_tab'])}"],
            ["Σ tidak diketahui", "T² = n(x̄ − μ₀)ᵀS⁻¹(x̄ − μ₀)", "(n−1)p/(n−p) · F(α; p; n−p)", f"{n(A['chi'], 2)} lawan {n(A['T2_tab'])}"],
        ], kiri=[1]),
        rumus(r"\chi^2=n(\bar{\mathbf x}-\boldsymbol\mu_0)^T\boldsymbol\Sigma^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)\sim\chi^2_p\qquad T^2=n(\bar{\mathbf x}-\boldsymbol\mu_0)^T\mathbf S^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)\sim\frac{(n-1)p}{n-p}F_{p,\,n-p}",
              ket=[("n", "ukuran sampel, 12"), ("p", "jumlah variabel, 2"), (r"\boldsymbol\mu_0", "vektor spesifikasi (250; 4,0)")]),
        jebak("Memakai uji t terpisah untuk tiap variabel di soal A2. Soal minta pengujian bersama, jadi harus multivariat.",
              "Menulis μ₀ sebagai rata-rata sampel. μ₀ adalah spesifikasi perusahaan."),
    )})

b2.append({
    "id": "a-uji", "judul": "Uji vektor rata-rata dengan χ²",
    "meta": "Soal A2, 10 poin",
    "kenapa": f"""<p>Pertanyaannya, apakah batch ini memenuhi spesifikasi berat dan kadar air secara bersama-sama. Selisih −0,90 gram dan +0,31% kelihatan kecil,
    tetapi χ² menimbang selisih itu dengan keragaman dan korelasi kedua variabel. {mk('Selisih yang searah dengan korelasi lebih mudah dimaklumi daripada selisih yang berlawanan arah')},
    dan di soal ini berat turun sementara kadar air naik padahal korelasinya positif.</p>""",
    "blok": T(
        uji([
            ["Hipotesis", L(r"\(H_0:\boldsymbol\mu=\boldsymbol\mu_0=(250;\,4{,}0)^T\) (hasil produksi memenuhi spesifikasi)<br>\(H_1:\boldsymbol\mu\ne\boldsymbol\mu_0\) (hasil produksi tidak memenuhi spesifikasi)")],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", L(r"\(\chi^2=n(\bar{\mathbf x}-\boldsymbol\mu_0)^T\boldsymbol\Sigma^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)=12\times«q»=«chi»\)", q=n(A["q"], 4), chi=n(A["chi"], 2))],
            ["Daerah kritis", L(r"Tolak \(H_0\) jika \(\chi^2>\chi^2_{(0,05;2)}=«t»\)", t=n(A["chi_tab"]))],
            ["Keputusan", f"{n(A['chi'], 2)} &gt; {n(A['chi_tab'])}, p-value &lt; 0,001, maka <b>H0 ditolak</b>"],
            ["Kesimpulan", "Pada taraf signifikansi 5%, hasil produksi batch tersebut tidak memenuhi spesifikasi perusahaan secara bersama-sama (berat bersih 250 gram dan kadar air 4,0%)."],
        ]),
        jalur(
            Kertas=[kertas(L(r"""<p><b>Hipotesis</b> \(H_0:\boldsymbol\mu=(250;\,4{,}0)^T\), \(H_1:\boldsymbol\mu\ne(250;\,4{,}0)^T\). <b>Taraf signifikansi</b> α = 0,05.</p>
            <p><b>Statistik uji</b> \(\chi^2=n(\bar{\mathbf x}-\boldsymbol\mu_0)^T\boldsymbol\Sigma^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)\)</p>
            <p>\[\bar{\mathbf x}-\boldsymbol\mu_0=\begin{bmatrix}-0{,}90\\0{,}31\end{bmatrix},\quad|\boldsymbol\Sigma|=«det»,\quad\boldsymbol\Sigma^{-1}=\begin{bmatrix}«i11»&«i12»\\«i12»&«i22»\end{bmatrix}\]</p>
            <p>\[\begin{aligned}(\bar{\mathbf x}-\boldsymbol\mu_0)^T\boldsymbol\Sigma^{-1}(\bar{\mathbf x}-\boldsymbol\mu_0)&=«s1»+«s2»+«s3»=«q»\\ \chi^2&=12\times«q»=«chi»\end{aligned}\]</p>
            <p><b>Daerah kritis</b> tolak H₀ jika χ² &gt; χ²(0,05; 2) = «t». <b>Keputusan</b> «chi» &gt; «t», H₀ ditolak.</p>
            <p><b>Kesimpulan</b> Pada α = 5%, batch tidak memenuhi spesifikasi berat bersih dan kadar air secara bersama-sama.</p>""",
                det=n(A["det"], 6), i11=n(inv[0][0], 4), i12=n(inv[0][1], 4), i22=n(inv[1][1], 4), s1=n(A["suku"][0], 4), s2=n(A["suku"][1], 4), s3=n(A["suku"][2], 4),
                q=n(A["q"], 4), chi=n(A["chi"], 2), t=n(A["chi_tab"])))],
            Kalkulator=[kalk([kk(["CALC"], "Pakai rumus yang tersimpan dari langkah 1.3, isi A = 1.858, B = 0.262, C = 0.066, X = −0.9, Y = 0.31."),
                              kk(["="], "χ² hitung.", xn(A["chi"], 4))], judul="memakai rumus CALC")],
            Excel=[sheet("A", "BCD", [
                [3, cell("n", tx=1, b=1), cell("12", hl=1)],
                [4, cell("μ₀", tx=1, b=1), cell("250", hl=1), cell("4", hl=1)],
                [5, cell("x̄", tx=1, b=1), cell("249.1", hl=1), cell("4.31", hl=1)],
                ["gap"],
                [17, cell("χ² hitung", tx=1, b=1), cell(xn(A["chi"], 3), f="=C3*C16")],
                [18, cell("χ² tabel", tx=1, b=1), cell(xn(A["chi_tab"], 3), f="=CHISQ.INV.RT(0.05,2)")],
                [19, cell("p-value", tx=1, b=1), cell(f"{A['p_chi']:.2E}", f="=CHISQ.DIST.RT(C17,2)")],
                [20, cell("Keputusan", tx=1, b=1), cell("Tolak H0", f='=IF(C17>C18,"Tolak H0","Gagal tolak H0")', tx=1)],
            ], cat="Blok Σ (C7:D8), |Σ|, Σ⁻¹, dan bentuk kuadrat ada di baris 7 sampai 16, lihat langkah 1.2 dan 1.3.")],
        ),
        catat("<p>Kalau memakai T² karena menganggap Σ tidak diketahui, statistiknya tetap 84,07 tetapi nilai kritisnya (11)(2)/10 × F(0,05; 2; 10) = 2,2 × 4,103 = "
              + n(A["T2_tab"]) + ". Keputusan tetap tolak H₀ dan jawaban ini diterima dosen. Tulis alasan pemilihan uji dalam satu kalimat.</p>"),
        jebak("Lupa mengalikan n. Bentuk kuadrat 7,006 bukan statistik uji.", "Menulis kesimpulan hanya tolak H0, tanpa menyebut spesifikasi berat dan kadar air."),
    )})

b2.append({
    "id": "a-selang", "judul": "Selang kepercayaan simultan 95%",
    "meta": "Soal A3, 5 poin. Menjawab variabel mana penyebab penolakan",
    "kenapa": f"""<p>Uji χ² hanya bilang batch tidak memenuhi spesifikasi. Selang kepercayaan tiap rata-rata menunjukkan {mk('variabel mana yang keluar dari spesifikasi')}.
    Rumusnya memakai akar nilai tabel uji yang sama, supaya kesimpulan selang konsisten dengan uji bersama.</p>""",
    "blok": T(
        rumus(r"\bar x_j\pm\sqrt{\chi^2_{(\alpha;p)}}\sqrt{\frac{\sigma_{jj}}{n}},\qquad\sqrt{5{,}991}=2{,}448",
              ket=[(r"\sigma_{jj}", "varians variabel ke-j dari diagonal Σ")]),
        kertas(L(r"""<p>\[\mu_1:\;249{,}10\pm2{,}448\sqrt{\tfrac{1{,}858}{12}}=249{,}10\pm2{,}448(«se1»)=249{,}10\pm«m1»\;\Rightarrow\;«l1»\le\mu_1\le«u1»\text{ gram}\]</p>
        <p>\[\mu_2:\;4{,}31\pm2{,}448\sqrt{\tfrac{0{,}066}{12}}=4{,}31\pm2{,}448(«se2»)=4{,}31\pm«m2»\;\Rightarrow\;«l2»\le\mu_2\le«u2»\,\%\]</p>
        <p><b>Interpretasi</b> Dengan kepercayaan 95%, rata-rata berat bersih berada antara «l1» dan «u1» gram. Selang memuat 250 gram, jadi berat bersih masih sesuai spesifikasi.
        Rata-rata kadar air berada antara «l2»% dan «u2»%, tidak memuat 4,0% dan seluruhnya di atas spesifikasi. Kadar air adalah penyebab utama batch tidak memenuhi spesifikasi.</p>""",
                 se1=n(A["se"][0], 4), se2=n(A["se"][1], 4), m1=n(A["kchi"] * A["se"][0]), m2=n(A["kchi"] * A["se"][1]),
                 l1=n(A["ci_chi"][0][0], 2), u1=n(A["ci_chi"][0][1], 2), l2=n(A["ci_chi"][1][0], 2), u2=n(A["ci_chi"][1][1], 2))),
        kalk([kk([["249.1−√(5.991)×√(1.858÷12)"], "="], "Batas bawah μ₁.", xn(A["ci_chi"][0][0], 3)),
              kk(["◀"], "Kembali ke rumus, ganti − jadi + lalu =.", xn(A["ci_chi"][0][1], 3))], judul="satu selang"),
        tabel(["Metode", "Pengali", "μ₁ berat bersih", "μ₂ kadar air"], [
            ["Simultan χ² (Σ diketahui)", n(A["kchi"]), f"({n(A['ci_chi'][0][0], 2)}; {n(A['ci_chi'][0][1], 2)})", f"({n(A['ci_chi'][1][0], 2)}; {n(A['ci_chi'][1][1], 2)})"],
            ["Simultan T²", n(A["kT2"]), f"({n(A['ci_T2'][0][0], 2)}; {n(A['ci_T2'][0][1], 2)})", f"({n(A['ci_T2'][1][0], 2)}; {n(A['ci_T2'][1][1], 2)})"],
            ["Bonferroni t(0,0125; 11)", n(A["tb"]), f"({n(A['ci_bon_t'][0][0], 2)}; {n(A['ci_bon_t'][0][1], 2)})", f"({n(A['ci_bon_t'][1][0], 2)}; {n(A['ci_bon_t'][1][1], 2)})"],
            ["Univariat z(0,025)", n(A["z"]), f"({n(A['ci_z'][0][0], 2)}; {n(A['ci_z'][0][1], 2)})", f"({n(A['ci_z'][1][0], 2)}; {n(A['ci_z'][1][1], 2)})"],
        ], judul="Alternatif yang diterima dosen, asal konsisten dengan uji yang dipilih", sorot=[0]),
        jebak("Memakai √(σjj) tanpa dibagi n. Selang jadi terlalu lebar dan semua spesifikasi termuat.",
              "Menyimpulkan berat bersih juga menyimpang. Dengan selang simultan, 250 masih termuat. Dengan Bonferroni z versi susulan, 250 tidak termuat, jadi kesimpulan harus mengikuti metode yang ditulis."),
        latihan(q("Versi susulan (x̄₂ = 4,41, σ₂₂ = 0,076). Berapa batas bawah selang simultan μ₂?", AS["ci_chi"][1][0], f"4,41 − 2,4477 × √(0,076/12) = {n(AS['ci_chi'][1][0])}.", 0.003),
                q("Versi susulan, batas atas selang simultan μ₁ (σ₁₁ = 1,868)?", AS["ci_chi"][0][1], f"249,10 + 2,4477 × √(1,868/12) = {n(AS['ci_chi'][0][1])}.", 0.003)),
    )})

b2.append({
    "id": "a-latihan", "judul": "Latihan penuh versi susulan",
    "meta": "Kerjakan dulu di kertas, baru cek angkanya",
    "kenapa": "<p>Soal susulan memakai x̄ = (249,10; 4,41) dan Σ = [1,868 0,262; 0,262 0,076] dengan n = 12 dan spesifikasi yang sama. Pakai rumus CALC yang sudah tersimpan, lalu tulis enam bagian uji di kertas.</p>",
    "blok": T(
        latihan(q("Berapa (x̄ − μ₀)ᵀΣ⁻¹(x̄ − μ₀)?", AS["q"], f"= {n(AS['q'], 4)}.", 0.003),
                q("Berapa χ² hitung?", AS["chi"], f"12 × {n(AS['q'], 4)} = {n(AS['chi'])}. Lebih dari 5,991, H0 ditolak.", 0.05),
                q("Berapa batas atas selang simultan μ₂?", AS["ci_chi"][1][1], f"4,41 + 2,4477 × 0,0796 = {n(AS['ci_chi'][1][1])}.", 0.003), judul="Bagian A versi susulan"),
        kartu("Kesimpulan yang diharapkan", "<p>Pada α = 5%, vektor rata-rata hasil produksi berbeda signifikan dari spesifikasi. Selang kadar air (4,215; 4,605) tidak memuat 4,0%, sedangkan selang berat bersih (248,134; 250,066) memuat 250. Penolakan terutama disebabkan kadar air yang terlalu tinggi, sehingga QC perlu memeriksa proses pengeringan atau penyimpanan bahan.</p>", "catat"),
    )})

# =====================================================================
# BABAK 3 BAGIAN B
# =====================================================================
d = B["d"]; Sd = B["Sd"]; invd = B["inv"]
b3 = []
rows_d = [[str(i + 1), n(B["seb"][i][0], 1), str(int(B["seb"][i][1])), n(B["ses"][i][0], 1), str(int(B["ses"][i][1])), n(d[i][0], 1), str(int(d[i][1]))] for i in range(10)]
rows_d.append(["Jumlah", "", "", "", "", n(B["sum"][0], 1), str(int(B["sum"][1]))])
b3.append({
    "id": "b-selisih", "judul": "Selisih tiap pasangan dan vektor d̄",
    "meta": "Soal B1, 5 poin. PT Retail Makmur, 10 staf marketing",
    "kenapa": f"""<p>Sebelum dan sesudah pelatihan diukur pada orang yang sama, jadi kedua sampel tidak saling bebas. Triknya, {mk('ubah dua sampel menjadi satu sampel selisih')}
    d = sesudah − sebelum. Setelah itu soal berubah jadi uji vektor rata-rata satu populasi dengan μ₀ = 0, persis Bagian A dengan Σ tidak diketahui.</p>""",
    "blok": T(
        tabel(["Sales", "X₁ sebelum", "X₂ sebelum", "X₁ sesudah", "X₂ sesudah", "d₁", "d₂"], rows_d, sorot=[10]),
        jalur(
            Kertas=[kertas(L(r"""<p>\[\bar{\mathbf d}=\begin{bmatrix}\bar d_1\\\bar d_2\end{bmatrix}=\begin{bmatrix}49{,}5/10\\18/10\end{bmatrix}=\begin{bmatrix}4{,}95\\1{,}80\end{bmatrix}\]</p>
            <p><b>Interpretasi</b> Setelah pelatihan, nilai penjualan rata-rata naik Rp4,95 juta per staf per bulan dan jumlah kunjungan pelanggan rata-rata naik 1,8 kunjungan.</p>"""))],
            Kalkulator=[kalk([
                kk(["MODE", "2", "2"], "Mode STAT, pilih A+BX (dua kolom X dan Y)."),
                kk([["1.6"], "=", ["13"], "=", ["9.5"], "="], "Isi kolom X dengan d₁ satu per satu, = setelah tiap angka. Lanjut sampai 2.2."),
                kk(["▶", "▲"], "Pindah ke kolom Y baris pertama, isi d₂ (2, 1, 3, −1, 0, 0, 4, 5, 2, 2)."),
                kk(["AC", "SHIFT", "1", "4", "2", "="], "STAT, Var, x̄. Rata-rata d₁.", xn(B["db"][0], 2)),
                kk(["AC", "SHIFT", "1", "4", "5", "="], "STAT, Var, ȳ. Rata-rata d₂.", xn(B["db"][1], 2)),
            ], judul="mode STAT", cat="Data tetap tersimpan selama tidak keluar dari mode STAT. Langkah 3.2 memakai data yang sama. Nomor menu diambil dari fx-350ES PLUS, kalau berbeda cari label Var dan x̄.")],
            Excel=[sheet("B", "BCDEFGH", [
                [3, cell("Sales", tx=1, b=1), cell("X1 seb", tx=1, b=1), cell("X2 seb", tx=1, b=1), cell("X1 ses", tx=1, b=1), cell("X2 ses", tx=1, b=1), cell("d1", tx=1, b=1), cell("d2", tx=1, b=1)],
                [4, "1", "45", "15", "46.6", "17", cell("1.6", f="=E4-C4", k="Sesudah dikurangi sebelum, tarik sampai baris 13."), cell("2", f="=F4-D4")],
                [5, "2", "47.9", "27", "60.9", "28", cell("13", f="=E5-C5", d=1), cell("1", f="=F5-D5", d=1)],
                ["gap"],
                [13, "10", "46.7", "18", "48.9", "20", cell("2.2", f="=E13-C13", d=1), cell("2", f="=F13-D13", d=1)],
                [15, cell("d̄", tx=1, b=1), "", "", "", "", cell("4.95", f="=AVERAGE(G4:G13)", hl=1), cell("1.8", f="=AVERAGE(H4:H13)", hl=1)],
            ], cat="Isi G4 dan H4 lalu tarik sampai baris 13.")],
            SPSS=[dialog("Compute Variable", "Transform > Compute Variable", [
                {"l": "Target Variable", "v": "d1", "a": "Nama kolom baru. Ulangi untuk d2 dengan rumus X2_ses − X2_seb."},
                {"l": "Numeric Expression", "v": "X1_ses - X1_seb", "a": "Urutan sesudah dikurangi sebelum supaya tanda positif berarti naik."}])],
        ),
        jebak("Membalik arah selisih tanpa menyebutnya. Kalau d = sebelum − sesudah, tanda d̄ dan selang terbalik, tetapi T² dan keputusan tetap sama. Sebutkan definisinya di jawaban.",
              "Menguji dua sampel bebas (T² dua populasi). Data berpasangan harus lewat selisih."),
    )})

b3.append({
    "id": "b-sd", "judul": "Matriks kovarians selisih S_d",
    "meta": "Bagian dari soal B2. Dikerjakan pakai jumlah kuadrat atau langsung dari mode STAT",
    "kenapa": f"""<p>Σ selisih tidak diketahui, jadi diestimasi dengan S_d dari 10 selisih. Rumus komputasi memakai Σd², Σd₁d₂, dan d̄, angka yang semuanya keluar dari mode STAT.
    Kovarians tidak tersedia langsung di fx-350ES PLUS, tetapi bisa diambil lewat {mk('s₁₂ = r · s₁ · s₂')}.</p>""",
    "blok": T(
        rumus(r"s_{d,ik}=\frac{\sum_j d_{ij}d_{kj}-n\bar d_i\bar d_k}{n-1}=r_{ik}\,s_{d_i}\,s_{d_k}",
              ket=[("r_{ik}", "korelasi selisih variabel i dan k"), ("s_{d_i}", "simpangan baku selisih variabel i (pembagi n − 1)")]),
        jalur(
            Kertas=[kertas(L(r"""<p>Dari data, \(\sum d_1^2=«ss1»\), \(\sum d_2^2=«ss2»\), \(\sum d_1d_2=«sc»\).</p>
            <p>\[s_{d,11}=\frac{443{,}09-10(4{,}95)^2}{9}=«s11»,\quad s_{d,22}=\frac{64-10(1{,}8)^2}{9}=«s22»,\quad s_{d,12}=\frac{103{,}2-10(4{,}95)(1{,}8)}{9}=«s12»\]</p>
            <p>\[\mathbf S_d=\begin{bmatrix}«s11»&«s12»\\«s12»&«s22»\end{bmatrix}\]</p>""",
                ss1=n(B["sum_sq"][0], 2), ss2=n(B["sum_sq"][1], 0), sc=n(B["sum_cross"], 1), s11=n(Sd[0][0]), s22=n(Sd[1][1]), s12=n(Sd[0][1])))],
            Kalkulator=[kalk([
                kk(["AC", "SHIFT", "1", "4", "4", "="], "STAT, Var, xσn−1. Simpangan baku d₁.", xn(B["sdd"][0], 4)),
                kk(["x²", "=", "SHIFT", "RCL", "(−)"], "Kuadratkan jadi s_d,11 lalu simpan ke A.", xn(Sd[0][0], 4)),
                kk(["AC", "SHIFT", "1", "4", "7", "=", "x²", "=", "SHIFT", "RCL", "hyp"], "STAT, Var, yσn−1 dikuadratkan, simpan ke C.", xn(Sd[1][1], 4)),
                kk(["AC", "SHIFT", "1", "5", "3", "="], "STAT, Reg, r. Korelasi d₁ dan d₂.", xn(B["r"], 4)),
                kk(["×", "√", "ALPHA", "(−)", "×", "√", "ALPHA", "hyp", "=", "SHIFT", "RCL", "°'\""], "r × s₁ × s₂ = s_d,12, simpan ke B.", xn(Sd[0][1], 4)),
            ], judul="lanjutan mode STAT", cat="Setelah A, B, C terisi, keluar ke mode COMP (MODE 1). Memori tidak hilang, jadi rumus CALC dari langkah 1.3 bisa langsung dipakai. Σd² dan Σd₁d₂ ada di SHIFT 1, menu Sum, kalau ingin menulis cara jumlah kuadrat.")],
            Excel=[sheet("B", "BFGH", [
                [17, cell("S_d", tx=1, b=1), "", cell(xn(Sd[0][0], 4), f="=VAR.S(G4:G13)", k="Varians sampel, pembagi n − 1."), cell(xn(Sd[0][1], 4), f="=COVARIANCE.S(G4:G13,H4:H13)", k="Kovarians sampel. Pakai .S, bukan .P.")],
                [18, "", "", cell(xn(Sd[1][0], 4), f="=COVARIANCE.S(G4:G13,H4:H13)"), cell(xn(Sd[1][1], 4), f="=VAR.S(H4:H13)")],
            ])],
        ),
        jebak("Memakai COVARIANCE.P atau xσn. Uji T² memakai pembagi n − 1.", "Menulis Σd² sebagai (Σd)². 443,09 berbeda jauh dengan 49,5² = 2450,25."),
    )})

b3.append({
    "id": "b-uji", "judul": "Uji T² Hotelling data berpasangan",
    "meta": "Soal B2, 10 poin",
    "kenapa": f"""<p>Setelah S_d ada, uji T² sama persis dengan Bagian A, tinggal μ₀ diganti 0 dan Σ diganti S_d. Bedanya di nilai kritis, {mk('T² dibandingkan dengan F yang dikali (n−1)p/(n−p)')}.</p>""",
    "blok": T(
        uji([
            ["Hipotesis", r"\(H_0:\boldsymbol\delta=\mathbf 0\) (tidak ada perbedaan kinerja sebelum dan setelah pelatihan)<br>\(H_1:\boldsymbol\delta\ne\mathbf 0\) (ada perbedaan kinerja)"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", L(r"\(T^2=n\,\bar{\mathbf d}^T\mathbf S_d^{-1}\bar{\mathbf d}=10\times«q»=«T2»\)", q=n(B["q"], 4), T2=n(B["T2"]))],
            ["Daerah kritis", L(r"Tolak \(H_0\) jika \(T^2>\frac{(n-1)p}{n-p}F_{(0,05;2;8)}=2{,}25\times«F»=«Tt»\)", F=n(B["Ftab"]), Tt=n(B["T2tab"]))],
            ["Keputusan", f"{n(B['T2'])} &gt; {n(B['T2tab'])}, setara F = {n(B['Fh'])} &gt; {n(B['Ftab'])}, p-value = {n(B['pval'])}, maka <b>H0 ditolak</b>"],
            ["Kesimpulan", "Pada α = 5%, terdapat perbedaan kinerja secara multivariat (nilai penjualan dan jumlah kunjungan bersama-sama) antara sebelum dan setelah pelatihan. Kedua komponen d̄ positif, jadi pelatihan meningkatkan kinerja staf."],
        ]),
        jalur(
            Kertas=[kertas(L(r"""<p>\[|\mathbf S_d|=(«s11»)(«s22»)-(«s12»)^2=«det»,\qquad\mathbf S_d^{-1}=\frac{1}{«det»}\begin{bmatrix}«s22»&-«s12»\\-«s12»&«s11»\end{bmatrix}=\begin{bmatrix}«i11»&«i12»\\«i12»&«i22»\end{bmatrix}\]</p>
            <p>\[\begin{aligned}\bar{\mathbf d}^T\mathbf S_d^{-1}\bar{\mathbf d}&=«i11»(4{,}95)^2+2(«i12»)(4{,}95)(1{,}80)+«i22»(1{,}80)^2\\&=«a»«b»+«c»=«q»\\T^2&=10\times«q»=«T2»\end{aligned}\]</p>
            <p>\[T^2_{\text{kritis}}=\frac{(n-1)p}{n-p}F_{(0,05;2;8)}=\frac{9\times2}{8}(«F»)=«Tt»\]</p>
            <p><b>Keputusan</b> «T2» &gt; «Tt», H₀ ditolak. Setara \(F=\frac{n-p}{(n-1)p}T^2=«Fh»>«F»\).</p>""",
                s11=n(Sd[0][0]), s22=n(Sd[1][1]), s12=n(Sd[0][1]), det=n(B["det"]), i11=n(invd[0][0], 5), i12=n(invd[0][1], 5), i22=n(invd[1][1], 5),
                a=n(B["suku"][0], 4), b=n(B["suku"][1], 4), c=n(B["suku"][2], 4), q=n(B["q"], 4), T2=n(B["T2"]), F=n(B["Ftab"]), Tt=n(B["T2tab"]), Fh=n(B["Fh"])))],
            Kalkulator=[kalk([
                kk(["MODE", "1"], "Kembali ke COMP. A, B, C masih berisi S_d dari langkah 3.2."),
                kk([["4.95"], "SHIFT", "RCL", ")", ["1.8"], "SHIFT", "RCL", "S⇔D"], "Simpan d̄₁ ke X dan d̄₂ ke Y."),
                kk([["10(CX²−2BXY+AY²)÷(AC−B²)"], "="], "Rumus yang sama dengan Bagian A, angka depan diganti n = 10.", xn(B["T2"], 4)),
                kk([["8÷18×Ans"], "="], "F hitung dari T².", xn(B["Fh"], 4)),
            ], judul="T² dengan memori")],
            SPSS=[dialog("Multivariate", "Analyze > General Linear Model > Multivariate", [
                {"l": "Dependent Variables", "daftar": ["d1", "d2"], "a": "Hanya variabel selisih. Tidak perlu Fixed Factor, yang diuji adalah intercept (rata-rata selisih = 0)."},
                {"l": "Fixed Factor(s)", "v": "(kosong)"}]),
                spss("Multivariate Tests", [["Effect", "", "Value", "F", "Hypothesis df", "Error df", "Sig."]], [
                    [{"v": "Intercept", "r": 4}, "Pillai's Trace", sp(B["hot_trace"] / (1 + B["hot_trace"])), sp(B["Fh"]), "2.000", "8.000", sig(B["pval"])],
                    [None, "Wilks' Lambda", sp(1 / (1 + B["hot_trace"])), sp(B["Fh"]), "2.000", "8.000", sig(B["pval"])],
                    [None, "Hotelling's Trace", {"v": sp(B["hot_trace"]), "hl": 1}, sp(B["Fh"]), "2.000", "8.000", sig(B["pval"])],
                    [None, "Roy's Largest Root", sp(B["hot_trace"]), sp(B["Fh"]), "2.000", "8.000", sig(B["pval"])],
                ], lab=2, baca=[f"SPSS tidak menampilkan T² langsung. T² = (n − 1) × Hotelling's Trace = 9 × {n(B['hot_trace'])} = {n(B['T2'])}.",
                                f"F = {n(B['Fh'])} dan Sig. = {n(B['pval'])} sama dengan hitungan tangan, jadi keputusan bisa langsung dari Sig. &lt; 0,05."])],
            Excel=[sheet("B", "BFGH", [
                [20, cell("S_d⁻¹", tx=1, b=1), "", cell(xn(invd[0][0], 5), f="=MINVERSE(G17:H18)"), cell(xn(invd[0][1], 5), f="=MINVERSE(G17:H18)", d=1)],
                [21, "", "", cell(xn(invd[1][0], 5), f="=MINVERSE(G17:H18)", d=1), cell(xn(invd[1][1], 5), f="=MINVERSE(G17:H18)", d=1)],
                [23, cell("T²", tx=1, b=1), "", cell(xn(B["T2"], 3), f="=10*MMULT(MMULT(G15:H15,G20:H21),TRANSPOSE(G15:H15))", hl=1)],
                [24, cell("T² kritis", tx=1, b=1), "", cell(xn(B["T2tab"], 3), f="=(9*2/8)*F.INV.RT(0.05,2,8)")],
                [25, cell("F hitung", tx=1, b=1), "", cell(xn(B["Fh"], 3), f="=(8/(9*2))*G23")],
                [26, cell("p-value", tx=1, b=1), "", cell(xn(B["pval"], 4), f="=F.DIST.RT(G25,2,8)")],
            ])],
        ),
        jebak("Membandingkan T² langsung dengan F tabel (4,459) tanpa pengali 2,25.", "Memakai F(0,05; 2; 9). Derajat bebas penyebut n − p = 8."),
    )})

b3.append({
    "id": "b-univariat", "judul": "Uji t tiap variabel",
    "meta": "Soal B3, 2 × 10 poin",
    "kenapa": f"""<p>Setelah uji bersama ditolak, soal minta melihat tiap variabel. Ini uji t berpasangan biasa, {mk('satu uji untuk tiap variabel')}, dengan simpangan baku selisih dari diagonal S_d.</p>""",
    "blok": T(
        rumus(r"t_i=\frac{\bar d_i}{s_{d_i}/\sqrt n},\qquad\text{tolak }H_0\text{ jika }|t_i|>t_{(0,025;\,n-1)}=2{,}262"),
        tabel(["Variabel", "d̄ᵢ", "s_dᵢ", "s_dᵢ/√10", "t hitung", "p-value", "Keputusan"], [
            ["Nilai penjualan X₁", n(B["db"][0], 2), n(B["sdd"][0]), n(B["se"][0], 4), n(B["t"][0]), n(B["pt"][0]), "Tolak H0"],
            ["Jumlah kunjungan X₂", n(B["db"][1], 2), n(B["sdd"][1]), n(B["se"][1], 4), n(B["t"][1]), n(B["pt"][1]), "Tolak H0"],
        ], kiri=[0]),
        jalur(
            Kertas=[kertas(L(r"""<p><b>Nilai penjualan</b> \(H_0:\delta_1=0,\;H_1:\delta_1\ne0\). \(t_1=\dfrac{4{,}95}{«s1»/\sqrt{10}}=«t1»\). |«t1»| &gt; 2,262, H₀ ditolak.
            Nilai penjualan berbeda signifikan sebelum dan setelah pelatihan, rata-rata naik Rp4,95 juta.</p>
            <p><b>Jumlah kunjungan</b> \(H_0:\delta_2=0,\;H_1:\delta_2\ne0\). \(t_2=\dfrac{1{,}80}{«s2»/\sqrt{10}}=«t2»\). |«t2»| &gt; 2,262, H₀ ditolak.
            Jumlah kunjungan berbeda signifikan, rata-rata naik 1,8 kunjungan.</p>""", s1=n(B["sdd"][0]), s2=n(B["sdd"][1]), t1=n(B["t"][0]), t2=n(B["t"][1])))],
            SPSS=[dialog("Paired-Samples T Test", "Analyze > Compare Means > Paired-Samples T Test", [
                {"l": "Pair 1", "v": "X1_ses  dan  X1_seb", "a": "Variable1 diisi sesudah, Variable2 sebelum, supaya selisih bertanda positif."},
                {"l": "Pair 2", "v": "X2_ses  dan  X2_seb"}]),
                spss("Paired Samples Test", [[{"v": "", "c": 1}, {"v": "Paired Differences", "c": 5}, {"v": "t", "r": 2}, {"v": "df", "r": 2}, {"v": "Sig. (2-tailed)", "r": 2}],
                                             ["", "Mean", "Std. Deviation", "Std. Error Mean", "95% CI Lower", "95% CI Upper"]], [
                    ["Pair 1 X1_ses - X1_seb", sp(B["db"][0], 5), sp(B["sdd"][0], 5), sp(B["se"][0], 5), sp(B["ci_t"][0][0], 5), sp(B["ci_t"][0][1], 5), {"v": sp(B["t"][0]), "hl": 1}, "9", sig(B["pt"][0])],
                    ["Pair 2 X2_ses - X2_seb", sp(B["db"][1], 5), sp(B["sdd"][1], 5), sp(B["se"][1], 5), sp(B["ci_t"][1][0], 5), sp(B["ci_t"][1][1], 5), {"v": sp(B["t"][1]), "hl": 1}, "9", sig(B["pt"][1])],
                ], baca=["Kolom t dan Sig. langsung dipakai untuk keputusan.", "Kolom 95% CI di sini selang t univariat, bukan selang simultan yang diminta soal B4."])],
        ),
        jebak("Memakai t(0,05; 9) = 1,833 yang satu arah. H1 tidak sama dengan, jadi dua arah."),
    )})

b3.append({
    "id": "b-selang", "judul": "Selang simultan vektor perbedaan",
    "meta": "Soal B4, 5 poin",
    "kenapa": f"""<p>Selang simultan T² lebih lebar daripada selang t biasa karena menjaga tingkat kepercayaan 95% untuk kedua variabel sekaligus. Akibatnya, {mk('selang kunjungan memuat 0 walaupun uji t-nya signifikan')}. Ini bukan salah hitung, tetapi konsekuensi metode yang dipakai.</p>""",
    "blok": T(
        rumus(r"\bar d_i\pm\sqrt{\frac{(n-1)p}{n-p}F_{(\alpha;p;n-p)}}\sqrt{\frac{s_{d,ii}}{n}},\qquad\sqrt{10{,}033}=3{,}167"),
        kertas(L(r"""<p>\[\delta_1:\;4{,}95\pm3{,}167(«se1»)=4{,}95\pm«m1»\;\Rightarrow\;«l1»\le\delta_1\le«u1»\text{ juta Rp}\]</p>
        <p>\[\delta_2:\;1{,}80\pm3{,}167(«se2»)=1{,}80\pm«m2»\;\Rightarrow\;«l2»\le\delta_2\le«u2»\text{ kunjungan}\]</p>
        <p><b>Interpretasi</b> Dengan kepercayaan 95% simultan, peningkatan rata-rata nilai penjualan setelah pelatihan berada antara Rp«l1» juta dan Rp«u1» juta. Selang tidak memuat 0, jadi peningkatan penjualan signifikan.
        Peningkatan rata-rata kunjungan berada antara «l2» dan «u2» kunjungan. Selang memuat 0, jadi secara simultan peningkatan kunjungan belum dapat dipastikan.</p>""",
                 se1=n(B["se"][0], 4), se2=n(B["se"][1], 4), m1=n(B["kT"] * B["se"][0]), m2=n(B["kT"] * B["se"][1]),
                 l1=n(B["ci_T2"][0][0], 2), u1=n(B["ci_T2"][0][1], 2), l2=n(B["ci_T2"][1][0], 2), u2=n(B["ci_T2"][1][1], 2))),
        tabel(["Metode", "Pengali", "δ₁ penjualan", "δ₂ kunjungan"], [
            ["Simultan T²", n(B["kT"]), f"({n(B['ci_T2'][0][0], 2)}; {n(B['ci_T2'][0][1], 2)})", f"({n(B['ci_T2'][1][0], 2)}; {n(B['ci_T2'][1][1], 2)})"],
            ["Bonferroni t(0,0125; 9)", n(B["tbon"]), f"({n(B['ci_bon'][0][0], 2)}; {n(B['ci_bon'][0][1], 2)})", f"({n(B['ci_bon'][1][0], 2)}; {n(B['ci_bon'][1][1], 2)})"],
            ["Univariat t(0,025; 9)", n(B["ttab"]), f"({n(B['ci_t'][0][0], 2)}; {n(B['ci_t'][0][1], 2)})", f"({n(B['ci_t'][1][0], 2)}; {n(B['ci_t'][1][1], 2)})"],
        ], judul="Alternatif yang diterima dosen", sorot=[0]),
        jebak("Memakai √F (2,112) sebagai pengali. Yang diakarkan adalah T² kritis 10,033.", "Menyimpulkan kunjungan pasti tidak naik. Yang benar, belum dapat dipastikan pada kepercayaan simultan 95%."),
    )})

b3.append({
    "id": "b-latihan", "judul": "Latihan versi susulan Bagian B",
    "meta": "Ringkasan dari pembahasan susulan",
    "kenapa": "<p>Versi susulan memberi d̄ = (4,97; 1,50) dan S_d = [21,9646 1,55; 1,55 2,9444] dengan n = 10. Isi A, B, C, X, Y di kalkulator lalu jalankan rumus CALC yang sama.</p>",
    "blok": T(latihan(
        q("Berapa |S_d|?", BS["det"], f"21,9646 × 2,9444 − 1,55² = {n(BS['det'], 4)}.", 0.01),
        q("Berapa T² hitung?", BS["T2"], f"T² = 10 × 1,5905 = {n(BS['T2'])}. Lebih dari 10,033, H0 ditolak.", 0.02),
        q("Berapa t hitung untuk jumlah kunjungan?", BS["t"][1], f"1,50 / √(2,9444/10) = {n(BS['t'][1])}. Lebih dari 2,262, H0 ditolak.", 0.005), judul="Bagian B versi susulan"))})

# =====================================================================
# BABAK 4 BAGIAN C
# =====================================================================
GS = ["Grid", "Racetrack", "Free-flow"]; VS = C["var"]; mi = C["mi"]; uni = C["uni"]; mv = C["mv"]; box = C["box"]; bart = C["bart"]; nm = C["nm"]
b4 = []
b4.append({
    "id": "c-model", "judul": "Bagian C, kasus dan model linear",
    "meta": "Soal C1, 2 poin. Minimarket Belanja Hemat, 3 tata letak × 15 toko, 3 variabel respon",
    "kenapa": f"""<p>Tiga kelompok dibandingkan pada tiga variabel sekaligus, jadi metodenya MANOVA satu arah. {mk('MANOVA dipakai karena ketiga respon saling berkorelasi')},
    sehingga menguji tiap respon terpisah dengan ANOVA akan mengabaikan hubungan itu dan memperbesar peluang salah tolak. Alur pengerjaannya selalu asumsi dulu, baru uji, baru uji lanjut.</p>""",
    "blok": T(
        rumus(r"\mathbf X_{ij}=\boldsymbol\mu+\boldsymbol\tau_i+\boldsymbol\varepsilon_{ij},\qquad i=1,2,3;\;j=1,2,\dots,15",
              ket=[(r"\mathbf X_{ij}", "vektor respon (penjualan, transaksi, lama kunjungan) toko ke-j pada tata letak ke-i"), (r"\boldsymbol\mu", "vektor rata-rata umum"),
                   (r"\boldsymbol\tau_i", "efek tata letak ke-i (1 grid, 2 racetrack, 3 free-flow)"), (r"\boldsymbol\varepsilon_{ij}", "vektor error, diasumsikan berdistribusi normal multivariat N₃(0, Σ)")]),
        tabel(["Tata letak", "Penjualan (juta Rp)", "Jumlah transaksi", "Lama kunjungan (menit)"],
              [[GS[i]] + [f"{n(mi[i][j], 2)} ({n(C['sdi'][i][j], 2)})" for j in range(3)] for i in range(3)] + [["Total"] + [n(C["xbar"][j], 2) for j in range(3)]],
              judul="Rata-rata (simpangan baku) tiap kelompok", kiri=[0]),
        {"t": "alur", "item": [
            {"b": "1. Asumsi", "isi": "Normal multivariat, antarvariabel dependen (Bartlett), kovarians homogen (Box's M).", "small": "Soal C2, 15 poin"},
            {"b": "2. MANOVA", "isi": "Wilks' Lambda kalau asumsi terpenuhi, Pillai kalau kovarians tidak homogen.", "small": "Soal C3, 10 poin"},
            {"b": "3. Uji lanjut", "isi": "Perbandingan berganda per variabel untuk mencari pasangan tata letak yang berbeda.", "small": "Soal C4, 10 poin"},
            {"b": "4. Saran", "isi": "Rekomendasi tata letak yang merujuk angka hasil uji.", "small": "Soal C5, 3 poin"},
        ]},
        jebak("Menulis model univariat X_ij = μ + τ_i + ε_ij tanpa menyebut bahwa X, μ, τ, ε adalah vektor berukuran 3.", "Lupa menyebut batas indeks i dan j."),
    )})

b4.append({
    "id": "c-data", "judul": "Menyiapkan data di SPSS",
    "meta": "Data dari Excel dosen, 45 baris",
    "kenapa": f"""<p>Data Excel dosen menulis nama kelompok hanya di baris pertama tiap kelompok. Di SPSS, {mk('setiap baris harus punya kode kelompok')}, dan kode berupa angka 1, 2, 3 dengan label nama.
    Tambahkan juga kolom nomor urut 1 sampai 45 yang dipakai untuk trik jarak Mahalanobis di langkah berikutnya.</p>""",
    "blok": T(
        tabel(["Name", "Type", "Values", "Isi"], [
            ["No", "Numeric", "", "1 sampai 45, nomor urut toko"],
            ["Kelompok", "Numeric", "1 = Grid, 2 = Racetrack, 3 = Free-flow", "Faktor"],
            ["Y1", "Numeric", "", "Penjualan (juta Rp)"],
            ["Y2", "Numeric", "", "Jumlah transaksi"],
            ["Y3", "Numeric", "", "Lama kunjungan (menit)"],
        ], judul="Variable View", kiri=[2, 3]),
        dialog("Value Labels", "Variable View > kolom Values pada baris Kelompok", [
            {"l": "Value", "v": "1", "a": "Kode angka. SPSS tidak menerima teks sebagai faktor di GLM."},
            {"l": "Label", "v": "Grid"},
            {"l": "Daftar", "daftar": ["1 = \"Grid\"", "2 = \"Racetrack\"", "3 = \"Free-flow\""], "a": "Tekan Add setelah tiap pasangan, lalu OK."}]),
        jebak("Menyalin kolom Kelompok apa adanya dari Excel sehingga 42 baris kosong.", "Mengurutkan data sebelum membuat kolom No. Kolom No harus sesuai urutan asli supaya hasil bisa dicocokkan."),
    )})

qq_pts = [[nm["q"][i], nm["d2s"][i]] for i in range(C["N"])]
b4.append({
    "id": "c-normal", "judul": "Asumsi normal multivariat",
    "meta": "Bagian dari soal C2, 5 poin. Jarak Mahalanobis, proporsi, dan korelasi dengan kuantil χ²",
    "kenapa": f"""<p>Kalau data berdistribusi normal multivariat, jarak Mahalanobis kuadrat tiap pengamatan mengikuti χ² dengan p derajat bebas. Ada dua cara memeriksanya.
    Pertama, {mk('sekitar setengah jarak harus berada di bawah median χ²(0,5; 3) = 2,366')}. Kedua, jarak yang diurutkan harus berkorelasi tinggi dengan kuantil χ²,
    sehingga titik di plot Q-Q mengikuti garis lurus.</p>""",
    "blok": T(
        rumus(r"d_j^2=(\mathbf x_j-\bar{\mathbf x})^T\mathbf S^{-1}(\mathbf x_j-\bar{\mathbf x}),\qquad q_j=\chi^2_{p}\!\left(\frac{j-0{,}5}{n}\right),\qquad \hat p=\frac{\#\{d_j^2\le\chi^2_{(0,5;p)}\}}{n}",
              ket=[(r"d_j^2", "jarak Mahalanobis kuadrat pengamatan ke-j"), ("q_j", "kuantil χ² untuk urutan ke-j setelah d² diurutkan naik"), (r"\hat p", "proporsi jarak di bawah median χ²")]),
        jalur(
            SPSS=[dialog("Linear Regression", "Analyze > Regression > Linear", [
                    {"l": "Dependent", "v": "No", "a": "Nomor urut sebagai dependen. Isi dependen tidak berpengaruh ke jarak Mahalanobis, yang dihitung hanya dari variabel independen."},
                    {"l": "Independent(s)", "daftar": ["Y1", "Y2", "Y3"], "a": "Tiga variabel respon MANOVA."},
                    {"seksi": "Save"}, {"l": "Mahalanobis (kotak Distances)", "cek": True, "a": "Centang Mahalanobis. SPSS menambah kolom MAH_1 di Data View."}]),
                  dialog("Compute Variable", "Data > Sort Cases (MAH_1 ascending), lalu Transform > Compute Variable", [
                    {"l": "Target Variable", "v": "q"},
                    {"l": "Numeric Expression", "v": "IDF.CHISQ(($CASENUM - 0.5)/45, 3)", "a": "$CASENUM adalah nomor baris setelah diurutkan. Hasilnya kuantil χ² dengan df 3."}]),
                  spss("Correlations", [["", "", "MAH_1", "q"]], [
                    [{"v": "MAH_1", "r": 3}, "Pearson Correlation", "1", {"v": sp(nm["r"]) + "**", "hl": 1}],
                    [None, "Sig. (2-tailed)", "", sig(nm["p_r"])], [None, "N", "45", "45"]], lab=2,
                    cat="**. Correlation is significant at the 0.01 level (2-tailed).",
                    baca=[f"Korelasi d² terurut dengan q sebesar {n(nm['r'])} dan signifikan, artinya titik Q-Q mengikuti garis lurus.",
                          f"Untuk proporsi, hitung banyak MAH_1 yang ≤ 2,366. Hasilnya {nm['jml']} dari 45, sehingga proporsi {n(nm['prop'])}."])],
            Excel=[sheet("C Normal", "BCDEFGHI", [
                [3, cell("No", tx=1, b=1), cell("Y1", tx=1, b=1), cell("Y2", tx=1, b=1), cell("Y3", tx=1, b=1), cell("d²", tx=1, b=1), cell("Rank", tx=1, b=1), cell("q", tx=1, b=1), cell("≤ median", tx=1, b=1)],
                [4, "1", "14.5", "75", "13.5", cell(xn(nm["d2"][0], 3), f="=MMULT(MMULT(C4:E4-$C$51:$E$51,$K$4:$M$6),TRANSPOSE(C4:E4-$C$51:$E$51))", k="Baris 51 berisi rata-rata, K4:M6 berisi S⁻¹ dari MINVERSE matriks kovarians. Di Excel lama tekan Ctrl+Shift+Enter."),
                 cell(str(int(sorted(nm["d2"]).index(nm["d2"][0]) + 1)), f="=RANK.EQ(F4,$F$4:$F$48,1)", k="Peringkat naik, 1 untuk d² terkecil."),
                 cell(xn(nm["q"][sorted(nm["d2"]).index(nm["d2"][0])], 3), f="=CHISQ.INV((G4-0.5)/45,3)"), cell("0", f="=IF(F4<=CHISQ.INV(0.5,3),1,0)")],
                [5, "2", "24.7", "89", "17.6", cell(xn(nm["d2"][1], 3), d=1), cell(str(int(sorted(nm["d2"]).index(nm["d2"][1]) + 1)), d=1), cell(xn(nm["q"][sorted(nm["d2"]).index(nm["d2"][1])], 3), d=1), cell("1", d=1)],
                ["gap"],
                [50, cell("Proporsi", tx=1, b=1), "", "", "", "", "", "", cell(xn(nm["prop"], 3), f="=AVERAGE(I4:I48)", hl=1)],
                [52, cell("Korelasi", tx=1, b=1), "", "", "", cell(xn(nm["r"], 4), f="=CORREL(F4:F48,H4:H48)", k="CORREL tidak peduli urutan baris karena q dipasangkan lewat peringkat d².", hl=1)],
            ], cat="Isi F4:I4 lalu tarik sampai baris 48. Matriks kovarians dibuat dengan COVARIANCE.S untuk tiap pasangan variabel.")],
        ),
        {"t": "grafik", "judul": "Plot Q-Q jarak Mahalanobis", "tinggi": 340, "cat": "Titik mengikuti garis y = x, tidak ada titik yang jauh menyimpang di ujung atas.",
         "cfg": {"x": [0, 12], "y": [0, 12], "dx": 0, "dy": 0, "xl": "Kuantil χ²(3)", "yl": "d² terurut",
                 "layer": [{"type": "line", "color": "var(--konteks)", "dash": "5 5", "pts": [[0, 0], [12, 12]]}, {"type": "pts", "color": "var(--k1)", "pts": qq_pts}],
                 "leg": [["var(--k1)", "Toko (45)"], ["var(--konteks)", "Garis y = x"]]}},
        uji([
            ["Hipotesis", "H0 data berdistribusi normal multivariat<br>H1 data tidak berdistribusi normal multivariat"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", f"Proporsi d² ≤ χ²(0,5; 3) = 2,366 adalah {nm['jml']}/45 = {n(nm['prop'])}. Korelasi d² dan q, r = {n(nm['r'])}"],
            ["Daerah kritis", "Tolak H0 jika proporsi &lt; 0,45 atau &gt; 0,55, atau jika korelasi tidak signifikan"],
            ["Keputusan", f"{n(nm['prop'])} berada di antara 0,45 dan 0,55, korelasi signifikan (p &lt; 0,001), maka <b>gagal tolak H0</b>"],
            ["Kesimpulan", "Data penjualan, jumlah transaksi, dan lama kunjungan berdistribusi normal multivariat."],
        ]),
        kartu("Sekalian cek outlier", f"<p>Dengan α = 0,001, batas outlier multivariat χ²(0,001; 3) = {n(nm['out_tab'])}. Jarak terbesar {n(nm['maxd2'])}, jadi tidak ada outlier multivariat. Batas α = 0,001 ini konvensi kelas sejak Kuis 1.</p>", "catat"),
        jebak("Menghitung jarak per kelompok lalu memakai df yang salah. Df χ² adalah jumlah variabel p = 3, bukan jumlah data.",
              "Memakai 0,5 sebagai batas proporsi tanpa rentang. Proporsi 0,467 tetap diterima karena berada di rentang 0,45 sampai 0,55."),
    )})

R = bart["R"]
b4.append({
    "id": "c-bartlett", "judul": "Uji Bartlett, antarvariabel saling berhubungan",
    "meta": "Bagian dari soal C2, 5 poin",
    "kenapa": f"""<p>MANOVA bermanfaat kalau respon saling berkorelasi. Kalau respon saling bebas, cukup ANOVA per variabel. Uji Bartlett sphericity menguji {mk('apakah matriks korelasi sama dengan matriks identitas')},
    dan yang diharapkan justru H0 ditolak.</p>""",
    "blok": T(
        rumus(r"\chi^2=-\left(n-1-\frac{2p+5}{6}\right)\ln|\mathbf R|,\qquad df=\frac{p(p-1)}{2}"),
        jalur(
            SPSS=[dialog("Factor Analysis: Descriptives", "Analyze > Dimension Reduction > Factor, isi Y1 Y2 Y3, tombol Descriptives", [
                {"l": "KMO and Bartlett's test of sphericity", "cek": True, "a": "Satu-satunya centang yang dibutuhkan. Bagian lain dialog Factor dibiarkan default."}]),
                spss("KMO and Bartlett's Test", [], [
                    [{"v": "Kaiser-Meyer-Olkin Measure of Sampling Adequacy.", "c": 2}, sp(bart["kmo"])],
                    [{"v": "Bartlett's Test of Sphericity", "r": 3}, "Approx. Chi-Square", {"v": sp(bart["chi"]), "hl": 1}],
                    [None, "df", str(bart["df"])], [None, "Sig.", sig(bart["sig"])]], lab=2,
                    baca=["Yang dipakai hanya baris Bartlett. KMO tidak diminta di soal ini."])],
            Kertas=[kertas(L(r"""<p>\[\mathbf R=\begin{bmatrix}1&«r12»&«r13»\\«r12»&1&«r23»\\«r13»&«r23»&1\end{bmatrix},\qquad|\mathbf R|=«det»\]</p>
            <p>\[\chi^2=-\left(45-1-\tfrac{2(3)+5}{6}\right)\ln(«det»)=-(«c»)(«ln»)=«chi»\]</p>""",
                r12=n(R[0][1]), r13=n(R[0][2]), r23=n(R[1][2]), det=n(bart["detR"], 4), c=n(44 - 11 / 6, 4), ln=n(__import__("math").log(bart["detR"]), 4), chi=n(bart["chi"])))],
        ),
        uji([
            ["Hipotesis", "H0 ρ = I (matriks korelasi identik dengan matriks identitas, antarvariabel saling independen)<br>H1 ρ ≠ I (antarvariabel saling dependen)"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", f"χ² = {n(bart['chi'])}"],
            ["Daerah kritis", f"Tolak H0 jika χ² &gt; χ²(0,05; 3) = {n(bart['tab'])} atau p-value &lt; 0,05"],
            ["Keputusan", f"{n(bart['chi'])} &gt; {n(bart['tab'])}, p-value &lt; 0,001, maka <b>tolak H0</b>"],
            ["Kesimpulan", "Matriks korelasi tidak identik dengan matriks identitas, antarvariabel saling dependen, sehingga analisis MANOVA layak dilakukan."],
        ]),
        jebak("Menganggap tolak H0 sebagai asumsi tidak terpenuhi. Di uji ini tolak H0 justru yang diinginkan.", "Memakai df 45. Df Bartlett adalah p(p − 1)/2 = 3."),
    )})

b4.append({
    "id": "c-glm", "judul": "Menjalankan GLM Multivariate sekali jalan",
    "meta": "Satu kali Run menghasilkan Box's M, uji MANOVA, ANOVA per variabel, dan uji lanjut",
    "kenapa": f"""<p>Box's M, Wilks' Lambda, dan perbandingan berganda keluar dari satu menu. {mk('Atur semua centang sebelum menekan OK')}, supaya output cukup dibuka sekali dan tidak perlu mengulang di tengah ujian.</p>""",
    "blok": T(
        dialog("Multivariate", "Analyze > General Linear Model > Multivariate", [
            {"l": "Dependent Variables", "daftar": ["Y1 Penjualan", "Y2 Transaksi", "Y3 Lama kunjungan"], "a": "Tiga respon dimasukkan bersama."},
            {"l": "Fixed Factor(s)", "v": "Kelompok", "a": "Tata letak toko sebagai faktor."}], tombol=["OK", "Paste", "Reset", "Cancel"]),
        dialog("Multivariate: Options", "tombol Options", [
            {"l": "Descriptive statistics", "cek": True, "a": "Rata-rata tiap kelompok untuk interpretasi."},
            {"l": "Homogeneity tests", "cek": True, "a": "Memunculkan Box's M (dan uji Levene per variabel)."},
            {"l": "Significance level", "v": ".05"}], tombol=["Continue", "Cancel"]),
        dialog("Multivariate: Post Hoc Multiple Comparisons", "tombol Post Hoc", [
            {"l": "Post Hoc Tests for", "v": "Kelompok", "a": "Pindahkan faktor ke kotak kanan."},
            {"l": "Tukey", "cek": True, "a": "Uji lanjut yang dipakai kunci dosen. Angka p di kunci (0,010; 0,011; 0,003; 0,029) cocok dengan Tukey."},
            {"l": "LSD", "cek": False}], tombol=["Continue", "Cancel"]),
        jebak("Lupa Post Hoc sehingga harus Run ulang.", "Mencentang LSD lalu membandingkan dengan kunci. Hasil LSD membuat penjualan Racetrack lawan Free-flow signifikan, sedangkan kunci dosen menyatakan tidak."),
    )})

b4.append({
    "id": "c-boxm", "judul": "Uji Box's M, homogenitas matriks kovarians",
    "meta": "Bagian dari soal C2, 5 poin",
    "kenapa": f"""<p>MANOVA dengan Wilks' Lambda mengasumsikan ketiga tata letak punya matriks varians-kovarians yang sama. Box's M membandingkan log determinan kovarians tiap kelompok dengan kovarians gabungan.
    {mk('Di uji ini yang diharapkan gagal tolak H0')}.</p>""",
    "blok": T(
        rumus(r"M=(N-k)\ln|\mathbf S_p|-\sum_{i=1}^{k}(n_i-1)\ln|\mathbf S_i|,\qquad\chi^2\approx M(1-c_1),\;df=\frac{(k-1)p(p+1)}{2}=12"),
        spss("Box's Test of Equality of Covariance Matrices", [], [
            ["Box's M", sp(box["M"])], ["F", {"v": sp(box["F"]), "hl": 1}], ["df1", "12"], ["df2", sp(box["df2"])], ["Sig.", {"v": sig(box["sig"]), "hl": 1}]],
            cat="Tests the null hypothesis that the observed covariance matrices of the dependent variables are equal across groups.",
            baca=[f"F hitung {n(box['F'])} dibandingkan F(0,05; 12; 8548,6) = {n(box['Ftab'])}.", "Sig. 0,300 &gt; 0,05 memberi keputusan yang sama."]),
        tabel(["Kelompok", "Rank", "Log determinan"], [[GS[i], "3", n(box["logdet"][i])] for i in range(3)] + [["Pooled within-groups", "3", n(box["logdet_p"])]],
              judul="Log determinan dari SPSS (Discriminant) atau dihitung manual"),
        uji([
            ["Hipotesis", "H0 Σ₁ = Σ₂ = Σ₃ (matriks varians-kovarians antarkelompok homogen)<br>H1 minimal ada satu Σᵢ ≠ Σⱼ, i ≠ j (heterogen)"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", f"F Box's M = {n(box['F'])} (Box's M = {n(box['M'])})"],
            ["Daerah kritis", f"Tolak H0 jika F hitung &gt; F(0,05; 12; 8548,6) = {n(box['Ftab'])} atau p-value &lt; 0,05"],
            ["Keputusan", f"{n(box['F'])} &lt; {n(box['Ftab'])}, p-value = {n(box['sig'])}, maka <b>gagal tolak H0</b>"],
            ["Kesimpulan", "Matriks varians-kovarians ketiga tata letak toko homogen."],
        ]),
        jebak("Membalik kesimpulan seperti kunci ETS 2023 (tolak H0 tetapi ditulis homogen).", "Kalau Box's M tolak H0 di soal lain, MANOVA tetap jalan tetapi statistik yang dipakai Pillai's Trace karena lebih tahan terhadap kovarians yang tidak homogen."),
    )})

W_, B_ = C["W"], C["B"]
b4.append({
    "id": "c-wilks", "judul": "Uji MANOVA dengan Wilks' Lambda",
    "meta": "Soal C3, 10 poin",
    "kenapa": f"""<p>Wilks' Lambda membandingkan keragaman di dalam kelompok (W) dengan keragaman total (W + B). Kalau tata letak tidak berpengaruh, B kecil dan Λ mendekati 1.
    {mk('Semakin kecil Λ, semakin besar perbedaan antartata letak')}. Untuk tiga kelompok, Λ bisa diubah tepat menjadi statistik F.</p>""",
    "blok": T(
        rumus(r"\Lambda^*=\frac{|\mathbf W|}{|\mathbf B+\mathbf W|},\qquad k=3:\;F=\frac{1-\sqrt{\Lambda^*}}{\sqrt{\Lambda^*}}\cdot\frac{N-p-2}{p}\sim F_{2p,\;2(N-p-2)}",
              ket=[(r"\mathbf W", "matriks jumlah kuadrat dan hasil kali dalam kelompok (error)"), (r"\mathbf B", "matriks jumlah kuadrat dan hasil kali antarkelompok")]),
        jalur(
            SPSS=[spss("Multivariate Tests", [["Effect", "", "Value", "F", "Hypothesis df", "Error df", "Sig."]], [
                [{"v": "Intercept", "r": 4}, "Pillai's Trace", sp(mv["inter"]["pillai"]), sp(mv["inter"]["F"]), "3.000", "40.000", ".000"],
                [None, "Wilks' Lambda", sp(mv["inter"]["wilks"]), sp(mv["inter"]["F"]), "3.000", "40.000", ".000"],
                [None, "Hotelling's Trace", sp(mv["inter"]["hot"]), sp(mv["inter"]["F"]), "3.000", "40.000", ".000"],
                [None, "Roy's Largest Root", sp(mv["inter"]["roy"]), sp(mv["inter"]["F"]), "3.000", "40.000", ".000"],
                [{"v": "Kelompok", "r": 4}, "Pillai's Trace", sp(mv["kel"]["pillai"][0]), sp(mv["kel"]["pillai"][1]), "6.000", "82.000", sig(mv["kel"]["pillai"][4])],
                [None, {"v": "Wilks' Lambda", "hl": 1}, {"v": sp(mv["kel"]["wilks"][0]), "hl": 1}, {"v": sp(mv["kel"]["wilks"][1]), "hl": 1}, "6.000", "80.000", {"v": sig(mv["kel"]["wilks"][4]), "hl": 1}],
                [None, "Hotelling's Trace", sp(mv["kel"]["hot"][0]), sp(mv["kel"]["hot"][1]), "6.000", "78.000", sig(mv["kel"]["hot"][4])],
                [None, "Roy's Largest Root", sp(mv["kel"]["roy"][0]), sp(mv["kel"]["roy"][1]), "3.000", "41.000", sig(mv["kel"]["roy"][4])],
            ], lab=2, baca=["Baca baris Kelompok, bukan Intercept. Intercept hanya menguji apakah rata-rata umum sama dengan nol.",
                            "Pilih Wilks' Lambda karena ketiga asumsi terpenuhi. Kalau Box's M ditolak, pindah ke baris Pillai's Trace."])],
            Kertas=[kertas(L(r"""<p>\[\mathbf W=\begin{bmatrix}«w11»&«w12»&«w13»\\«w12»&«w22»&«w23»\\«w13»&«w23»&«w33»\end{bmatrix},\quad\mathbf B=\begin{bmatrix}«b11»&«b12»&«b13»\\«b12»&«b22»&«b23»\\«b13»&«b23»&«b33»\end{bmatrix}\]</p>
            <p>\[\Lambda^*=\frac{|\mathbf W|}{|\mathbf B+\mathbf W|}=\frac{«dW»}{«dT»}=«lam»\]</p>
            <p>\[F=\frac{1-\sqrt{«lam»}}{\sqrt{«lam»}}\cdot\frac{45-3-2}{3}=«F»,\qquad F_{(0,05;6;80)}=«Ft»\]</p>""",
                w11=n(W_[0][0], 2), w12=n(W_[0][1], 2), w13=n(W_[0][2], 2), w22=n(W_[1][1], 2), w23=n(W_[1][2], 2), w33=n(W_[2][2], 2),
                b11=n(B_[0][0], 2), b12=n(B_[0][1], 2), b13=n(B_[0][2], 2), b22=n(B_[1][1], 2), b23=n(B_[1][2], 2), b33=n(B_[2][2], 2),
                dW=f"{C['detW']:,.0f}".replace(",", "."), dT=f"{C['detT']:,.0f}".replace(",", "."), lam=n(C["Lam"], 4), F=n(C["F_ex"]), Ft=n(mv["F_tab_wilks"])))],
            Excel=[sheet("C Wilks", "BCDE", [
                [3, cell("W", tx=1, b=1), cell(xn(W_[0][0], 3), hl=1, k="Diagonal W adalah SS error tiap variabel dari tabel ANOVA, luar diagonal SP error. Dari SPSS, centang SSCP matrices di Options."), cell(xn(W_[0][1], 3), hl=1), cell(xn(W_[0][2], 3), hl=1)],
                [4, "", cell(xn(W_[1][0], 3), hl=1), cell(xn(W_[1][1], 3), hl=1), cell(xn(W_[1][2], 3), hl=1)],
                [5, "", cell(xn(W_[2][0], 3), hl=1), cell(xn(W_[2][1], 3), hl=1), cell(xn(W_[2][2], 3), hl=1)],
                ["gap"],
                [11, cell("|W|", tx=1, b=1), cell(f"{C['detW']:.0f}", f="=MDETERM(C3:E5)")],
                [12, cell("|W+B|", tx=1, b=1), cell(f"{C['detT']:.0f}", f="=MDETERM(C3:E5+C7:E9)", k="Ctrl+Shift+Enter di Excel lama karena ada penjumlahan blok.")],
                [13, cell("Λ", tx=1, b=1), cell(xn(C["Lam"], 4), f="=C11/C12", hl=1)],
                [14, cell("F", tx=1, b=1), cell(xn(C["F_ex"], 3), f="=(1-SQRT(C13))/SQRT(C13)*(45-3-2)/3")],
                [15, cell("F tabel", tx=1, b=1), cell(xn(mv["F_tab_wilks"], 3), f="=F.INV.RT(0.05,6,80)")],
            ], cat="Matriks B diisi di C7:E9 dengan cara yang sama (baris Kelompok pada SSCP).")],
        ),
        uji([
            ["Hipotesis", r"\(H_0:\boldsymbol\tau_1=\boldsymbol\tau_2=\boldsymbol\tau_3=\mathbf 0\) (tidak ada efek tata letak terhadap respon)<br>\(H_1:\) minimal terdapat satu \(\boldsymbol\tau_i\ne\mathbf 0\), i = 1, 2, 3"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Statistik uji", f"Wilks' Lambda = {n(C['Lam'], 4)}, F hitung = {n(C['F_ex'])}"],
            ["Daerah kritis", f"Tolak H0 jika F hitung &gt; F(0,05; 6; 80) = {n(mv['F_tab_wilks'])} atau p-value &lt; 0,05"],
            ["Keputusan", f"{n(C['F_ex'])} &gt; {n(mv['F_tab_wilks'])}, p-value &lt; 0,001, maka <b>tolak H0</b>"],
            ["Kesimpulan", "Minimal terdapat satu tata letak yang memberikan efek berbeda signifikan terhadap penjualan, jumlah transaksi, dan lama kunjungan secara bersama-sama."],
        ]),
        catat("<p>Tulis satu kalimat alasan memilih Wilks' Lambda, yaitu karena asumsi normal multivariat, dependensi, dan homogenitas kovarians semuanya terpenuhi. Kunci dosen memberi catatan khusus untuk kalimat ini.</p>"),
    )})

pas_rows = []
for j in range(3):
    for a in range(3):
        for b_ in range(3):
            if a == b_: continue
            r_ = next(x for x in uni[j]["tuk"] if x[0] == a and x[1] == b_)
            star = "*" if r_[4] < 0.05 else ""
            pas_rows.append([{"v": VS[j], "r": 6} if (a == 0 and b_ == 1) else None, {"v": GS[a], "r": 2} if b_ == (1 if a == 0 else 0) else None, GS[b_],
                             {"v": sp(r_[2], 4) + star, "hl": bool(star)}, sp(r_[3], 4), {"v": sig(r_[4]), "hl": bool(star)}, sp(r_[5], 4), sp(r_[6], 4)])
b4.append({
    "id": "c-tukey", "judul": "Perbandingan berganda per variabel",
    "meta": "Soal C4, 10 poin. Tukey HSD mengikuti kunci dosen",
    "kenapa": f"""<p>MANOVA hanya bilang ada perbedaan. Uji lanjut menjawab tata letak mana yang berbeda dan pada variabel apa. SPSS menampilkan ANOVA tiap variabel lalu tabel Multiple Comparisons.
    {mk('Setiap pasangan muncul dua kali')} (I lawan J dan J lawan I) dengan tanda selisih berlawanan, jadi cukup baca salah satunya.</p>""",
    "blok": T(
        spss("Tests of Between-Subjects Effects (baris Kelompok dan Error)", [["Source", "Dependent Variable", "Type III Sum of Squares", "df", "Mean Square", "F", "Sig."]],
             [[{"v": "Kelompok", "r": 3} if j == 0 else None, VS[j], sp(uni[j]["ssb"]), "2", sp(uni[j]["msb"]), sp(uni[j]["F"]), {"v": sig(uni[j]["sig"]), "hl": 1}] for j in range(3)]
             + [[{"v": "Error", "r": 3} if j == 0 else None, VS[j], sp(uni[j]["sse"]), "42", sp(uni[j]["mse"]), "", ""] for j in range(3)], lab=2,
             baca=[f"Ketiga variabel berbeda signifikan antartata letak (F tabel F(0,05; 2; 42) = {n(C['F_uni_tab'])}).", "Mean Square Error dipakai untuk menghitung HSD Tukey secara manual."]),
        spss("Multiple Comparisons, Tukey HSD", [["Dependent Variable", "(I) Kelompok", "(J) Kelompok", "Mean Difference (I-J)", "Std. Error", "Sig.", "95% CI Lower", "95% CI Upper"]],
             pas_rows, lab=3, cat="*. The mean difference is significant at the 0.05 level."),
        kertas(L(r"""<p>Cara manual untuk penjualan, \(HSD=q_{(0,05;3;42)}\sqrt{\frac{MSE}{n}}=«q»\sqrt{\frac{«mse»}{15}}=«hsd»\).
        Pasangan berbeda signifikan jika selisih rata-ratanya lebih dari «hsd».</p>
        <p>\(|\bar y_{\text{Race}}-\bar y_{\text{Grid}}|=«d21»>«hsd»\) signifikan, \(|\bar y_{\text{Race}}-\bar y_{\text{Free}}|=«d23»<«hsd»\) tidak signifikan,
        \(|\bar y_{\text{Free}}-\bar y_{\text{Grid}}|=«d31»<«hsd»\) tidak signifikan.</p>""",
                 q=n(uni[0]["qcrit"]), mse=n(uni[0]["mse"]), hsd=n(uni[0]["hsd"]), d21=n(mi[1][0] - mi[0][0], 2), d23=n(mi[1][0] - mi[2][0], 2), d31=n(mi[2][0] - mi[0][0], 2)),
               judul="Cara manual HSD (kalau diminta tanpa software)"),
        uji([
            ["Hipotesis", "Untuk tiap variabel dan tiap pasangan tata letak i dan j, H0 μᵢ = μⱼ, H1 μᵢ ≠ μⱼ"],
            ["Taraf signifikansi", "α = 0,05"],
            ["Daerah kritis", "Tolak H0 jika Sig. &lt; 0,05"],
            ["Kesimpulan", f"""<ol style="margin:0;padding-left:1.2em"><li>Penjualan, tata letak 2 (racetrack) lebih tinggi daripada tata letak 1 (grid) dengan selisih {n(mi[1][0] - mi[0][0], 2)} (p = {n(next(x[4] for x in uni[0]['tuk'] if x[0] == 1 and x[1] == 0))}). Pasangan 1–3 dan 2–3 tidak berbeda signifikan.</li>
            <li>Jumlah transaksi, tata letak 2 dan 3 lebih tinggi daripada tata letak 1, masing-masing {n(mi[1][1] - mi[0][1], 2)} (p = {n(next(x[4] for x in uni[1]['tuk'] if x[0] == 1 and x[1] == 0))}) dan {n(mi[2][1] - mi[0][1], 2)} (p = {n(next(x[4] for x in uni[1]['tuk'] if x[0] == 2 and x[1] == 0))}). Tata letak 2 dan 3 tidak berbeda signifikan.</li>
            <li>Lama kunjungan, tata letak 2 lebih tinggi daripada tata letak 1 dan 3, masing-masing {n(mi[1][2] - mi[0][2], 2)} (p &lt; 0,001) dan {n(mi[1][2] - mi[2][2], 2)} (p = {n(next(x[4] for x in uni[2]['tuk'] if x[0] == 1 and x[1] == 2))}). Tata letak 1 dan 3 tidak berbeda signifikan.</li></ol>"""],
        ], judul="Pengujian dan kesimpulan"),
        tabel(["Pasangan penjualan", "Tukey p", "LSD p"], [
            [f"{GS[a]} – {GS[b_]}", n(next(x[4] for x in uni[0]["tuk"] if x[0] == a and x[1] == b_)), n(next(x[4] for x in uni[0]["pas"] if x[0] == a and x[1] == b_))] for a, b_ in [(1, 0), (2, 0), (1, 2)]],
            judul="Kenapa Tukey, bukan LSD", sorot=[2]),
        jebak("Memakai LSD. LSD tidak mengoreksi banyaknya pasangan, sehingga Racetrack – Free-flow di penjualan menjadi signifikan (p = 0,037) dan kesimpulan berbeda dengan kunci.",
              "Membaca baris Intercept atau Error di tabel ANOVA sebagai efek tata letak."),
    )})

b4.append({
    "id": "c-saran", "judul": "Rekomendasi yang merujuk hasil",
    "meta": "Soal C5, 3 poin",
    "kenapa": f"""<p>Kunci dosen menulis bahwa saran wajib merujuk hasil yang diperoleh. Jadi {mk('setiap saran harus menyebut variabel dan pasangan yang signifikan')}, bukan saran umum soal tata letak toko.</p>""",
    "blok": T(
        kertas("""<ol style="margin:0;padding-left:1.2em">
        <li>Memprioritaskan tata letak racetrack (tata letak 2), karena menghasilkan rata-rata penjualan, jumlah transaksi, dan lama kunjungan yang lebih tinggi secara signifikan daripada grid.</li>
        <li>Mempertimbangkan biaya perubahan sebelum memilih antara racetrack dan free-flow, karena keduanya tidak berbeda signifikan pada penjualan dan jumlah transaksi.
        Kalau biaya penerapan free-flow lebih rendah, tata letak tersebut dapat dipertimbangkan, dengan catatan lama kunjungan free-flow lebih rendah daripada racetrack.</li>
        <li>Mengganti tata letak grid secara bertahap, karena grid paling rendah pada ketiga variabel.</li></ol>"""),
        jebak("Merekomendasikan free-flow karena rata-rata transaksinya paling tinggi (94,40), padahal selisihnya dengan racetrack tidak signifikan."),
    )})

# =====================================================================
# BABAK 5 BAGIAN D
# =====================================================================
DIAG = """<div class="kartu"><div class="jdl">Diagram jalur KopiRindu (struktur, tanpa indikator)</div>
<svg viewBox="0 0 640 300" role="img" aria-label="Diagram jalur lima variabel laten" style="width:100%;max-width:640px;display:block;margin:0 auto">
<defs><marker id="pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10z" fill="#585a51"/></marker></defs>
<g font-family="Golos Text" font-size="15" text-anchor="middle" fill="#22261f">
<ellipse cx="90" cy="55" rx="70" ry="30" fill="#e6eee6" stroke="#2e5b44"/><text x="90" y="60">KL</text>
<ellipse cx="90" cy="150" rx="70" ry="30" fill="#e6eee6" stroke="#2e5b44"/><text x="90" y="155">PH</text>
<ellipse cx="90" cy="245" rx="70" ry="30" fill="#e6eee6" stroke="#2e5b44"/><text x="90" y="250">CM</text>
<ellipse cx="330" cy="150" rx="70" ry="30" fill="#f6e3a1" stroke="#c8800e"/><text x="330" y="155">KP</text>
<ellipse cx="560" cy="150" rx="70" ry="30" fill="#fffdf9" stroke="#952c46"/><text x="560" y="155">LP</text>
</g>
<g stroke="#585a51" stroke-width="1.8" fill="none" marker-end="url(#pn)">
<line x1="155" y1="68" x2="268" y2="135"/><line x1="160" y1="150" x2="258" y2="150"/><line x1="155" y1="232" x2="268" y2="165"/>
<line x1="400" y1="150" x2="488" y2="150"/><path d="M158,255 Q400,300 505,170"/></g>
<g font-family="Golos Text" font-size="13" fill="#585a51" text-anchor="middle"><text x="205" y="90">1</text><text x="210" y="142">2</text><text x="205" y="222">3</text><text x="444" y="142">4</text><text x="380" y="282">5</text></g>
</svg><p class="j" style="margin:8px 0 0">KL kualitas layanan, PH persepsi harga, CM citra merek (eksogen). KP kepuasan pelanggan (intervening). LP loyalitas pelanggan (endogen akhir). Nomor panah sesuai daftar pengaruh langsung.</p></div>"""
b5 = []
b5.append({
    "id": "d-diagram", "judul": "Menghitung pengaruh langsung dan tidak langsung",
    "meta": "Soal D1 dan D2, masing-masing 5 poin",
    "kenapa": f"""<p>Setiap panah satu arah antarvariabel laten adalah satu pengaruh langsung. Pengaruh tidak langsung muncul ketika jalur melewati variabel perantara.
    Di diagram ini perantaranya KP, jadi {mk('setiap variabel yang menunjuk ke KP punya jalur tidak langsung ke LP')}.</p>""",
    "blok": T(
        teks(DIAG),
        tabel(["No", "Pengaruh langsung"], [["1", "Kualitas Layanan (KL) → Kepuasan Pelanggan (KP)"], ["2", "Persepsi Harga (PH) → Kepuasan Pelanggan (KP)"],
                                            ["3", "Citra Merek (CM) → Kepuasan Pelanggan (KP)"], ["4", "Kepuasan Pelanggan (KP) → Loyalitas Pelanggan (LP)"], ["5", "Citra Merek (CM) → Loyalitas Pelanggan (LP)"]],
              judul="D1, 5 pengaruh langsung", kiri=[1]),
        tabel(["No", "Jalur pengaruh tidak langsung"], [["1", "KL → KP → LP"], ["2", "PH → KP → LP"], ["3", "CM → KP → LP"]], judul="D2, 3 pengaruh tidak langsung"),
        jebak("Menghitung panah indikator (loading) sebagai pengaruh langsung. Yang dihitung hanya panah antarvariabel laten.",
              "Lupa jalur CM → LP langsung, karena CM punya dua jalur ke LP, satu langsung dan satu lewat KP."),
    )})

LD = D["load"]
b5.append({
    "id": "d-loading", "judul": "Validitas indikator dari loading factor",
    "meta": "Soal D3, 10 poin",
    "kenapa": f"""<p>Loading factor λ menunjukkan seberapa kuat indikator mencerminkan variabel latennya. Batas yang dipakai kunci dosen {mk('λ ≥ 0,70')}.
    Indikator di bawah batas dinyatakan belum valid, dan biasanya dikeluarkan sebelum model dihitung ulang.</p>""",
    "blok": T(
        tabel(["Variabel laten", "Indikator dan loading", "Keterangan"], [
            ["Kualitas Layanan (KL)", "KL1 0,834; KL2 0,859; KL3 0,820; KL4 0,664", '<span class="turun">KL4 &lt; 0,70, tidak valid</span>'],
            ["Persepsi Harga (PH)", "PH1 0,900; PH2 0,891; PH3 0,884", "Semua valid"],
            ["Citra Merek (CM)", "CM1 0,848; CM2 0,856; CM3 0,870", "Semua valid"],
            ["Kepuasan Pelanggan (KP)", "KP1 0,899; KP2 0,894; KP3 0,880", "Semua valid"],
            ["Loyalitas Pelanggan (LP)", "LP1 0,829; LP2 0,845; LP3 0,850; LP4 0,798", "Semua valid"],
        ], kiri=[0, 1], sorot=[0]),
        kertas("<p><b>Jawaban</b> Tidak seluruh indikator valid. Sebanyak 16 dari 17 indikator memiliki loading factor ≥ 0,70. Indikator KL4 (aplikasi jarang mengalami gangguan saat memesan) memiliki loading factor 0,664 &lt; 0,70, sehingga belum valid dalam membentuk variabel Kualitas Layanan.</p>"),
        tabel(["Variabel", "AVE", "CR"], [[k_, n(D["ave"][k_]), n(D["cr"][k_])] for k_ in LD],
              judul="Tambahan kalau soal remidi minta validitas konvergen (AVE ≥ 0,50) dan reliabilitas (CR ≥ 0,70)"),
        rumus(r"AVE=\frac{\sum\lambda_i^2}{k},\qquad CR=\frac{\left(\sum\lambda_i\right)^2}{\left(\sum\lambda_i\right)^2+\sum\left(1-\lambda_i^2\right)}"),
        jebak("Menyatakan KL tidak valid sebagai variabel. Yang belum valid hanya indikator KL4, variabel KL tetap terbentuk dari KL1 sampai KL3 (AVE KL tetap di atas 0,50).",
              "Memakai batas 0,50 tanpa menyebutnya. Kalau memakai batas lain, tulis sumbernya, tetapi kunci dosen memakai 0,70."),
        latihan(q("Hitung AVE Persepsi Harga dari loading 0,900; 0,891; 0,884.", D["ave"]["PH"], f"(0,900² + 0,891² + 0,884²)/3 = {n(D['ave']['PH'])}.", 0.002)),
    )})

J = D["jal"]
b5.append({
    "id": "d-hitung", "judul": "Besar pengaruh tidak langsung dan total",
    "meta": "Persiapan kalau soal remidi memberi koefisien jalur. Angka koefisien di langkah ini contoh rekaan",
    "kenapa": f"""<p>Soal ETS hanya minta menyebut jalur, tetapi soal remidi bisa memberi koefisien jalur dan minta besarnya. Aturannya sederhana,
    {mk('pengaruh tidak langsung adalah hasil kali koefisien sepanjang jalur')}, dan pengaruh total adalah langsung ditambah tidak langsung.</p>""",
    "blok": T(
        rumus(r"\text{tidak langsung}_{X\to KP\to LP}=\beta_{KP,X}\times\beta_{LP,KP},\qquad\text{total}_{X\to LP}=\beta_{LP,X}+\beta_{KP,X}\,\beta_{LP,KP}"),
        tabel(["Jalur", "Langsung", "Tidak langsung", "Total ke LP"], [
            ["KL → LP", "0 (tidak ada panah)", f"{n(J['KL_KP'], 2)} × {n(J['KP_LP'], 2)} = {n(D['tl']['KL'], 4)}", n(D["tl"]["KL"], 4)],
            ["PH → LP", "0 (tidak ada panah)", f"{n(J['PH_KP'], 2)} × {n(J['KP_LP'], 2)} = {n(D['tl']['PH'], 4)}", n(D["tl"]["PH"], 4)],
            ["CM → LP", n(J["CM_LP"], 2), f"{n(J['CM_KP'], 2)} × {n(J['KP_LP'], 2)} = {n(D['tl']['CM'], 4)}", n(D["total_CM"], 4)],
        ], judul="Contoh koefisien KL→KP 0,31; PH→KP 0,24; CM→KP 0,36; KP→LP 0,52; CM→LP 0,29", sorot=[2]),
        jebak("Menjumlahkan koefisien sepanjang jalur. Yang benar dikalikan.", "Menulis pengaruh total KL ke LP sama dengan 0,31. 0,31 adalah pengaruh langsung KL ke KP, bukan ke LP."),
        latihan(q("Dengan koefisien contoh, berapa pengaruh total CM ke LP?", D["total_CM"], f"0,29 + 0,36 × 0,52 = {n(D['total_CM'], 4)}.", 0.002)),
    )})

# =====================================================================
# PENUTUP
# =====================================================================
kilat = [{
    "id": "kilat", "judul": "Jalur kilat remidi",
    "meta": "Urutan minimal 120 menit, angka kunci untuk cek, isi rumus A5",
    "kenapa": f"<p>Remidi formatnya mirip ETS, jadi strategi waktunya sama. {mk('Jalankan SPSS Bagian C lebih dulu')}, lalu kerjakan A dan B di kertas selama output dibaca.</p>",
    "blok": T(
        tabel(["Menit", "Kerjakan", "Alat"], [
            ["0–10", "Input data C ke SPSS, Value Labels, kolom No, regresi untuk MAH_1, Factor untuk Bartlett, GLM dengan Options dan Post Hoc Tukey", "SPSS"],
            ["10–30", "Bagian A (interpretasi, χ², selang). Simpan rumus CALC", "Kertas, kalkulator"],
            ["30–60", "Bagian B (d, S_d lewat STAT, T², t, selang)", "Kertas, kalkulator, cek di Excel"],
            ["60–100", "Bagian C, tulis enam bagian uji untuk normal, Bartlett, Box's M, Wilks, lalu Tukey dan saran", "Output SPSS, kertas"],
            ["100–115", "Bagian D, hitung panah dan cek loading", "Kertas"],
            ["115–120", "Cek kesimpulan tiap uji menyebut konteks soal", "-"],
        ], kiri=[1]),
        tabel(["Angka kunci", "Nilai"], [
            ["A χ², tabel", f"{n(A['chi'], 2)} lawan {n(A['chi_tab'])}"], ["A selang kadar air", f"({n(A['ci_chi'][1][0], 2)}; {n(A['ci_chi'][1][1], 2)})"],
            ["B d̄, T², tabel", f"(4,95; 1,80), {n(B['T2'])} lawan {n(B['T2tab'])}"], ["B t₁, t₂", f"{n(B['t'][0])} dan {n(B['t'][1])}"],
            ["C proporsi, Bartlett χ²", f"{n(nm['prop'])} dan {n(bart['chi'])}"], ["C Box's M F, sig", f"{n(box['F'])} dan {n(box['sig'])}"],
            ["C Wilks Λ, F, tabel", f"{n(C['Lam'], 4)}, {n(C['F_ex'])} lawan {n(mv['F_tab_wilks'])}"],
        ], judul="Untuk cek cepat", kiri=[0]),
        kartu("Isi rumus A5 yang disarankan", ul(
            "Invers 2×2 dan rumus CALC 12(CX²−2BXY+AY²)÷(AC−B²), plus letak tombol A, B, C, X, Y.",
            "χ² satu populasi, T² satu populasi, T² berpasangan, nilai kritis (n−1)p/(n−p)·F.",
            "Selang simultan χ², T², Bonferroni, dan uji t univariat.",
            "s₁₂ = r·s₁·s₂ dan rumus komputasi kovarians.",
            "Normal multivariat (proporsi 0,45 sampai 0,55, korelasi), Bartlett, Box's M, Wilks dan transformasi F untuk k = 3, HSD Tukey.",
            "Kalimat H0/H1 tiap uji asumsi dan arah keputusan yang diharapkan.",
            "AVE, CR, aturan pengaruh tidak langsung dan total.")),
        kartu("Kesalahan yang paling sering", ul(
            "Diagonal S dianggap simpangan baku.", "Df F di Bagian B ditulis 9, seharusnya n − p = 8.",
            "Box's M tolak H0 ditulis homogen.", "Bartlett tolak H0 dianggap asumsi gagal.", "Uji lanjut pakai LSD, kesimpulan berbeda dengan kunci.",
            "Kesimpulan hanya tolak H0 tanpa konteks soal."), "jebak"),
    )}]

KONTEN = {
    "kode": "multivar-remidi-ets", "merek": "Remidi ETS Multivariat",
    "babak": [
        {"judul": "Mulai di sini", "nomor": "", "langkah": peta},
        {"judul": "1 · Bekal dasar", "nomor": "1", "langkah": b1},
        {"judul": "2 · Bagian A, satu populasi", "nomor": "2", "langkah": b2},
        {"judul": "3 · Bagian B, berpasangan", "nomor": "3", "langkah": b3},
        {"judul": "4 · Bagian C, MANOVA", "nomor": "4", "langkah": b4},
        {"judul": "5 · Bagian D, analisis jalur", "nomor": "5", "langkah": b5},
        {"judul": "Penutup", "nomor": "", "langkah": kilat},
    ],
}
js = "window.KONTEN = " + json.dumps(KONTEN, ensure_ascii=False) + ";\n"
open("../konten.js", "w").write(js)
print("konten.js", len(js) // 1024, "KB,", sum(len(b["langkah"]) for b in KONTEN["babak"]), "langkah")
