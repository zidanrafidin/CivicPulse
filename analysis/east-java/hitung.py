import pandas as pd, sys
df=pd.read_csv(sys.argv[1])
c=['belum_terverifikasi','belum_ditindaklanjuti','proses','selesai','tunda','arsip']
df['jp']=pd.to_numeric(df.jumlah_pengaduan.astype(str).str.replace('`',''),errors='coerce')
df['total']=df[c].sum(axis=1)
df=df[df.kabupaten_kota!='0']
df['daerah']=df.kabupaten_kota.str.replace('Kab. ','',regex=False).str.upper().str.strip()
df['periode']=df.periode_update.str.upper()
dup=['FEBRUARI 2024','MARET 2026']      # identical copies of the previous month
shift=['FEBRUARI 2025','SEPTEMBER 2025'] # columns shifted, total in wrong column
d=df[~df.periode.isin(dup+shift)]
mism=(d.jp!=d.total).sum()
print('months used:',d.periode.nunique(),'regions:',d.daerah.nunique(),'rows:',len(d),'rows jumlah!=sum:',mism)
g=d.groupby('daerah')[c+['total']].sum()
g['pct']=(g.belum_ditindaklanjuti+g.proses)/g.total*100
g['pct_incl_unverified']=(g.belum_terverifikasi+g.belum_ditindaklanjuti+g.proses)/g.total*100
g=g.sort_values('pct')
pd.set_option('display.width',200)
print(g.round(1).to_string())
for k in ['pct','pct_incl_unverified']:
    print(k,'min',round(g[k].min(),1),g[k].idxmin(),'max',round(g[k].max(),1),g[k].idxmax(),'median',round(g[k].median(),1))
tot=g[c+['total']].sum(); print('province overall pct', round((tot.belum_ditindaklanjuti+tot.proses)/tot.total*100,1), 'total complaints',int(tot.total))
g.round(2).to_csv(sys.argv[2])
# sensitivity: drop rows with jumlah mismatch
d2=d[d.jp==d.total]; g2=d2.groupby('daerah')[c+['total']].sum(); p2=(g2.belum_ditindaklanjuti+g2.proses)/g2.total*100
print('sensitivity (mismatch rows dropped): min',round(p2.min(),1),p2.idxmin(),'max',round(p2.max(),1),p2.idxmax(),'median',round(p2.median(),1))
