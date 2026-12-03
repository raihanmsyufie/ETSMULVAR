"""Hitung semua angka Panduan Remidi ETS Multivariat -> hasil.json."""
import json
import sys
import numpy as np
import pandas as pd
from scipy import stats

XL = sys.argv[1] if len(sys.argv) > 1 else "Data ETS MANOVA_DSB 2026.xlsx"
H = {}

# ================= Bagian A: 1 populasi, Sigma diketahui =================
def bagA(xbar, S, n, mu0, a=0.05):
    xbar, S, mu0 = map(np.array, (xbar, S, mu0))
    p = len(xbar)
    det = S[0, 0] * S[1, 1] - S[0, 1] ** 2
    inv = np.array([[S[1, 1], -S[0, 1]], [-S[0, 1], S[0, 0]]]) / det
    dif = xbar - mu0
    suku = [inv[0, 0] * dif[0] ** 2, 2 * inv[0, 1] * dif[0] * dif[1], inv[1, 1] * dif[1] ** 2]
    q = sum(suku)
    chi = n * q
    chi_tab = stats.chi2.ppf(1 - a, p)
    F_tab = stats.f.ppf(1 - a, p, n - p)
    T2_tab = (n - 1) * p / (n - p) * F_tab
    se = np.sqrt(np.diag(S) / n)
    kchi = np.sqrt(chi_tab)
    kT2 = np.sqrt(T2_tab)
    tb = stats.t.ppf(1 - a / (2 * p), n - 1)
    zb = stats.norm.ppf(1 - a / (2 * p))
    z = stats.norm.ppf(1 - a / 2)
    r12 = S[0, 1] / np.sqrt(S[0, 0] * S[1, 1])
    return dict(xbar=xbar.tolist(), S=S.tolist(), n=n, p=p, mu0=mu0.tolist(), dif=dif.tolist(), det=det, inv=inv.tolist(),
                suku=suku, q=q, chi=chi, chi_tab=chi_tab, p_chi=stats.chi2.sf(chi, p), F_tab=F_tab, T2_tab=T2_tab,
                p_T2=stats.f.sf(chi * (n - p) / ((n - 1) * p), p, n - p),
                sd=np.sqrt(np.diag(S)).tolist(), se=se.tolist(), r12=r12, kchi=kchi, kT2=kT2, tb=tb, zb=zb, z=z,
                ci_chi=[[x - kchi * s, x + kchi * s] for x, s in zip(xbar, se)],
                ci_T2=[[x - kT2 * s, x + kT2 * s] for x, s in zip(xbar, se)],
                ci_bon_t=[[x - tb * s, x + tb * s] for x, s in zip(xbar, se)],
                ci_bon_z=[[x - zb * s, x + zb * s] for x, s in zip(xbar, se)],
                ci_z=[[x - z * s, x + z * s] for x, s in zip(xbar, se)])

H["A"] = bagA([249.10, 4.31], [[1.858, 0.262], [0.262, 0.066]], 12, [250, 4.0])
H["A_sus"] = bagA([249.10, 4.41], [[1.868, 0.262], [0.262, 0.076]], 12, [250, 4.0])

# ================= Bagian B: berpasangan =================
seb = np.array([[45.0, 15], [47.9, 27], [47.8, 24], [42.4, 19], [48.2, 24], [45.2, 24], [49.3, 21], [42.0, 20], [52.8, 20], [46.7, 18]])
ses = np.array([[46.6, 17], [60.9, 28], [57.3, 27], [39.0, 18], [52.1, 24], [54.7, 24], [53.5, 25], [47.3, 25], [56.5, 22], [48.9, 20]])
d = ses - seb
n, p = d.shape
db = d.mean(0)
Sd = np.cov(d.T)
detd = np.linalg.det(Sd)
invd = np.linalg.inv(Sd)
sukuB = [invd[0, 0] * db[0] ** 2, 2 * invd[0, 1] * db[0] * db[1], invd[1, 1] * db[1] ** 2]
T2 = n * db @ invd @ db
Ftab = stats.f.ppf(.95, p, n - p)
T2tab = (n - 1) * p / (n - p) * Ftab
Fh = (n - p) / ((n - 1) * p) * T2
sdd = np.sqrt(np.diag(Sd))
se = sdd / np.sqrt(n)
t = db / se
ttab = stats.t.ppf(.975, n - 1)
kT = np.sqrt(T2tab)
tbon = stats.t.ppf(1 - .05 / 4, n - 1)
H["B"] = dict(seb=seb.tolist(), ses=ses.tolist(), d=d.tolist(), n=n, p=p, sum=d.sum(0).tolist(), db=db.tolist(),
              sum_sq=[float((d[:, 0] ** 2).sum()), float((d[:, 1] ** 2).sum())], sum_cross=float((d[:, 0] * d[:, 1]).sum()),
              Sd=Sd.tolist(), det=detd, inv=invd.tolist(), suku=sukuB, q=float(db @ invd @ db), T2=T2, Ftab=Ftab, T2tab=T2tab,
              Fh=Fh, pval=stats.f.sf(Fh, p, n - p), sdd=sdd.tolist(), se=se.tolist(), t=t.tolist(), ttab=ttab,
              pt=(2 * stats.t.sf(np.abs(t), n - 1)).tolist(), kT=kT, tbon=tbon,
              r=float(Sd[0, 1] / np.prod(sdd)),
              ci_T2=[[m - kT * s, m + kT * s] for m, s in zip(db, se)],
              ci_bon=[[m - tbon * s, m + tbon * s] for m, s in zip(db, se)],
              ci_t=[[m - ttab * s, m + ttab * s] for m, s in zip(db, se)],
              hot_trace=T2 / (n - 1))
# susulan (ringkasan dari pembahasan dosen)
dbs = np.array([4.97, 1.50]); Sds = np.array([[21.9646, 1.55], [1.55, 2.9444]])
H["B_sus"] = dict(db=dbs.tolist(), Sd=Sds.tolist(), det=float(np.linalg.det(Sds)), inv=np.linalg.inv(Sds).tolist(),
                  T2=float(10 * dbs @ np.linalg.inv(Sds) @ dbs), t=(dbs / np.sqrt(np.diag(Sds) / 10)).tolist())

# ================= Bagian C: MANOVA =================
df = pd.read_excel(XL)
df["Kelompok"] = df["Kelompok"].ffill()
VAR = ["Penjualan", "Transaksi", "Lama kunjungan"]
X = df.iloc[:, 2:5].values.astype(float)
g = df["Kelompok"].values
GS = ["Grid", "Racetrack", "Free-flow"]
N, p = X.shape; k = 3
ni = [int((g == s).sum()) for s in GS]
xbar = X.mean(0)
mi = [X[g == s].mean(0) for s in GS]
Si = [np.cov(X[g == s].T) for s in GS]
sdi = [X[g == s].std(0, ddof=1) for s in GS]
W = sum((ni[i] - 1) * Si[i] for i in range(k))
B = sum(ni[i] * np.outer(mi[i] - xbar, mi[i] - xbar) for i in range(k))
T = W + B
detW, detT = np.linalg.det(W), np.linalg.det(T)
Lam = detW / detT
F_ex = (1 - np.sqrt(Lam)) / np.sqrt(Lam) * (N - p - 2) / p
df1, df2 = 2 * p, 2 * (N - p - 2)
ev = np.sort(np.real(np.linalg.eigvals(np.linalg.inv(W) @ B)))[::-1]
s_ = min(p, k - 1); m_ = (abs(p - (k - 1)) - 1) / 2; nn = (N - k - p - 1) / 2
V = float(np.sum(ev / (1 + ev))); U = float(ev.sum()); roy = float(ev[0])
F_pil = (2 * nn + s_ + 1) / (2 * m_ + s_ + 1) * V / (s_ - V)
F_hot = 2 * (s_ * nn + 1) * U / (s_ ** 2 * (2 * m_ + s_ + 1))
r_ = max(p, k - 1); ve = N - k
F_roy = roy * (ve - r_ + (k - 1)) / r_
# intercept
Hint = N * np.outer(xbar, xbar)
lint = float(np.real(np.linalg.eigvals(np.linalg.inv(W) @ Hint)).max())
F_int = lint * (ve - p + 1) / p
mv = dict(
    kel=dict(pillai=[V, F_pil, s_ * (2 * m_ + s_ + 1), s_ * (2 * nn + s_ + 1)], wilks=[Lam, F_ex, df1, df2],
             hot=[U, F_hot, s_ * (2 * m_ + s_ + 1), 2 * (s_ * nn + 1)], roy=[roy, F_roy, r_, ve - r_ + (k - 1)]),
    inter=dict(pillai=lint / (1 + lint), wilks=1 / (1 + lint), hot=lint, roy=lint, F=F_int, df1=p, df2=ve - p + 1))
for key, v in mv["kel"].items():
    v.append(float(stats.f.sf(v[1], v[2], v[3])))
mv["F_tab_wilks"] = float(stats.f.ppf(.95, df1, df2))

# Box's M
Sp = W / (N - k)
M = (N - k) * np.log(np.linalg.det(Sp)) - sum((ni[i] - 1) * np.log(np.linalg.det(Si[i])) for i in range(k))
c1 = (sum(1 / (x - 1) for x in ni) - 1 / (N - k)) * (2 * p * p + 3 * p - 1) / (6 * (p + 1) * (k - 1))
c2 = (sum(1 / (x - 1) ** 2 for x in ni) - 1 / (N - k) ** 2) * (p - 1) * (p + 2) / (6 * (k - 1))
bdf1 = (k - 1) * p * (p + 1) / 2
bdf2 = (bdf1 + 2) / (c2 - c1 ** 2)
bF = M * (1 - c1 - bdf1 / bdf2) / bdf1
box = dict(M=M, c1=c1, c2=c2, chi=M * (1 - c1), df1=bdf1, df2=bdf2, F=bF, sig=float(stats.f.sf(bF, bdf1, bdf2)),
           Ftab=float(stats.f.ppf(.95, bdf1, bdf2)), chitab=float(stats.chi2.ppf(.95, bdf1)),
           logdet=[float(np.log(np.linalg.det(Si[i]))) for i in range(k)], logdet_p=float(np.log(np.linalg.det(Sp))))

# Bartlett sphericity (matriks korelasi = I), versi Factor Analysis SPSS
R = np.corrcoef(X.T)
bart_chi = -(N - 1 - (2 * p + 5) / 6) * np.log(np.linalg.det(R))
bart = dict(R=R.tolist(), detR=float(np.linalg.det(R)), chi=float(bart_chi), df=p * (p - 1) // 2,
            sig=float(stats.chi2.sf(bart_chi, p * (p - 1) / 2)), tab=float(stats.chi2.ppf(.95, p * (p - 1) / 2)),
            kmo=None)
Ri = np.linalg.inv(R)
P = -Ri / np.sqrt(np.outer(np.diag(Ri), np.diag(Ri)))
off = ~np.eye(p, dtype=bool)
bart["kmo"] = float((R[off] ** 2).sum() / ((R[off] ** 2).sum() + (P[off] ** 2).sum()))

# normal multivariat (Mahalanobis seluruh data)
Sall = np.cov(X.T)
Sinv = np.linalg.inv(Sall)
dev = X - xbar
d2 = np.einsum("ij,jk,ik->i", dev, Sinv, dev)
urut = np.argsort(d2)
d2s = d2[urut]
qi = stats.chi2.ppf((np.arange(1, N + 1) - 0.5) / N, p)
chi50 = stats.chi2.ppf(.5, p)
prop = float((d2 <= chi50).mean())
r_q = float(np.corrcoef(d2s, qi)[0, 1])
t_r = r_q * np.sqrt((N - 2) / (1 - r_q ** 2))
out_tab = stats.chi2.ppf(1 - .001, p)
nm = dict(Sall=Sall.tolist(), Sinv=Sinv.tolist(), d2=d2.tolist(), urut=urut.tolist(), d2s=d2s.tolist(), q=qi.tolist(),
          chi50=float(chi50), prop=prop, jml=int((d2 <= chi50).sum()), r=r_q, t_r=float(t_r), p_r=float(2 * stats.t.sf(abs(t_r), N - 2)),
          out_tab=float(out_tab), maxd2=float(d2.max()), n_out=int((d2 > out_tab).sum()),
          ket=[f"{g[i]} {int(df.iloc[i, 1])}" for i in range(N)])

# univariat dan LSD
uni = []
for j in range(p):
    sse = W[j, j]; ssb = B[j, j]
    mse = sse / (N - k); F = (ssb / (k - 1)) / mse
    pas = []
    se = np.sqrt(mse * (1 / 15 + 1 / 15))
    tt = stats.t.ppf(.975, N - k)
    for a in range(k):
        for b in range(k):
            if a == b: continue
            dlt = mi[a][j] - mi[b][j]
            tv = dlt / se
            pas.append([a, b, float(dlt), float(se), float(2 * stats.t.sf(abs(tv), N - k)), float(dlt - tt * se), float(dlt + tt * se)])
    qcrit = stats.studentized_range.ppf(.95, k, N - k)
    hsd = qcrit * np.sqrt(mse / 15)
    tuk = []
    for a in range(k):
        for b in range(k):
            if a == b: continue
            dlt = mi[a][j] - mi[b][j]
            pv = stats.studentized_range.sf(abs(dlt) / np.sqrt(mse / 15), k, N - k)
            tuk.append([a, b, float(dlt), float(se), float(pv), float(dlt - hsd), float(dlt + hsd)])
    uni.append(dict(ssb=float(ssb), sse=float(sse), msb=float(ssb / (k - 1)), mse=float(mse), F=float(F),
                    sig=float(stats.f.sf(F, k - 1, N - k)), pas=pas, tuk=tuk, se=float(se), qcrit=float(qcrit), hsd=float(hsd)))

H["C"] = dict(var=VAR, grup=GS, N=N, p=p, k=k, ni=ni, X=X.tolist(), g=g.tolist(), xbar=xbar.tolist(), mi=[m.tolist() for m in mi],
              sdi=[s.tolist() for s in sdi], sd_all=X.std(0, ddof=1).tolist(), Si=[s.tolist() for s in Si], W=W.tolist(), B=B.tolist(), T=T.tolist(), detW=detW, detT=detT,
              Lam=Lam, F_ex=F_ex, df1=df1, df2=df2, ev=ev.tolist(), mv=mv, box=box, bart=bart, nm=nm, uni=uni,
              t_lsd=float(stats.t.ppf(.975, N - k)), F_uni_tab=float(stats.f.ppf(.95, k - 1, N - k)))

# ================= Bagian D: SEM =================
LOAD = {"KL": [0.834, 0.859, 0.820, 0.664], "PH": [0.900, 0.891, 0.884], "CM": [0.848, 0.856, 0.870],
        "KP": [0.899, 0.894, 0.880], "LP": [0.829, 0.845, 0.850, 0.798]}
ave = {k_: float(np.mean(np.square(v))) for k_, v in LOAD.items()}
cr = {k_: float(np.sum(v) ** 2 / (np.sum(v) ** 2 + np.sum(1 - np.square(v)))) for k_, v in LOAD.items()}
# koefisien jalur contoh (rekaan buat latihan hitung pengaruh)
JAL = {"KL_KP": 0.31, "PH_KP": 0.24, "CM_KP": 0.36, "KP_LP": 0.52, "CM_LP": 0.29}
tl = {"KL": JAL["KL_KP"] * JAL["KP_LP"], "PH": JAL["PH_KP"] * JAL["KP_LP"], "CM": JAL["CM_KP"] * JAL["KP_LP"]}
H["D"] = dict(load=LOAD, ave=ave, cr=cr, jal=JAL, tl=tl, total_CM=JAL["CM_LP"] + tl["CM"])

json.dump(H, open("hasil.json", "w"), default=float, indent=1)

# ringkas buat dicocokkan
A = H["A"]; print("A chi", A["chi"], A["chi_tab"], A["ci_chi"], "T2tab", A["T2_tab"])
print("A_sus chi", H["A_sus"]["chi"])
b = H["B"]; print("B db", b["db"], "Sd", b["Sd"], "T2", b["T2"], b["T2tab"], "F", b["Fh"], b["pval"], "t", b["t"], b["pt"], "ci", b["ci_T2"])
print("B_sus T2", H["B_sus"]["T2"], H["B_sus"]["t"])
c = H["C"]; print("Wilks", c["Lam"], c["F_ex"], mv["F_tab_wilks"], "mv", mv["kel"])
print("Box", box); print("Bart", bart["chi"], bart["sig"], bart["kmo"])
print("NM prop", prop, nm["jml"], "r", r_q, "t", t_r, "maxd2", nm["maxd2"], nm["n_out"])
for j, u in enumerate(uni):
    print(VAR[j], "F", u["F"], u["sig"], [(GS[a][:4], GS[b_][:4], round(dl, 3), round(pv, 3)) for a, b_, dl, se_, pv, lo, hi in u["pas"] if a < b_])
print("AVE", ave, "CR", cr)
