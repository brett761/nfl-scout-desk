#!/usr/bin/env python3
"""Light ablation W2-W12 from locked feature stacks (descriptive). Writes /workspace/nfl-postmortem-w12/w12_abl.json.
DEN@PIT (W12) excluded: no frozen lock / feature stack."""
import json, statistics as st
WK='/workspace/nfl-scout-desk-publish/data/postmortem/weeks'
DESK='/workspace/nfl-scout/desk/data/postmortem/weeks'
OUT='/workspace/nfl-postmortem-w12'
rows=[]
for w in ['02','03','04','05','06','07','08','09','10','11']:
    for r in json.load(open(f'{DESK}/2026-W{w}.json'))['rows']:
        r=dict(r); r['wk']=int(w); rows.append(r)
for r in json.load(open(f'{OUT}/w12_rows.json'))['rows']:
    if not r.get('feature_stack_available',True): continue
    r=dict(r); r['wk']=12; rows.append(r)
LAY=['prior','fa','draft','madden','pff','pff_ytd','sos','return','injury']
CTX=['hfa','coach','prep','ats','travel','matchup','sched']
def comp(r,k):
    fs=r['feature_stack']
    if k in LAY: return fs['layers_home_minus_away'].get(k,0) or 0
    return fs.get(k,0) or 0
def pm(r,drop=None,scale=1.0):
    p=-r['model_home_spread']
    if drop: p-=(1-scale)*comp(r,drop)
    return p
def mae(R,f): return round(sum(abs(f(r)-r['actual_home_margin']) for r in R)/len(R),3)
def mkt(R): return round(sum(r['market_abs_error'] for r in R)/len(R),3)
pool=rows; wk=[r for r in rows if r['wk']==12]; fit=[r for r in rows if r['wk']<12]
out=dict(n_pool=len(pool),n_w12=len(wk),n_fit=len(fit),base_pool=mae(pool,pm),mkt_pool=mkt(pool),base_w12=mae(wk,pm),mkt_w12=mkt(wk),base_fit=mae(fit,pm))
out['drop']={k:mae(pool,lambda r,k=k:pm(r,k,0)) for k in LAY+CTX}
out['half']={k:mae(pool,lambda r,k=k:pm(r,k,0.5)) for k in ['prior','pff_ytd','injury','madden','pff']}
out['w12drop']={k:mae(wk,lambda r,k=k:pm(r,k,0)) for k in ['prior','pff_ytd','injury','madden','pff','hfa','travel','coach']}
def shrink(r,s):
    h=comp(r,'hfa'); return h+s*(-r['model_home_spread']-h)
sc=[0.25,0.4,0.5,0.6,0.8,1.0]
out['whole_pool']={str(s):mae(pool,lambda r,s=s:shrink(r,s)) for s in sc}
out['whole_w12']={str(s):mae(wk,lambda r,s=s:shrink(r,s)) for s in sc}
out['whole_fit']={str(s):mae(fit,lambda r,s=s:shrink(r,s)) for s in sc}
def grid(r,a,b): return pm(r)-(1-a)*comp(r,'prior')-(1-b)*comp(r,'pff_ytd')
G={f'{a}/{b}':(mae(fit,lambda r,a=a,b=b:grid(r,a,b)),mae(wk,lambda r,a=a,b=b:grid(r,a,b))) for a in [0,0.25,0.5,1.0] for b in [0,0.5,1.0]}
out['grid_rating_x_pffytd']={k:dict(fit_w2_w11=v[0],w12=v[1]) for k,v in G.items()}
bg=min(G,key=lambda k:G[k][0]); bw=min(out['whole_fit'],key=lambda k:out['whole_fit'][k])
out['oos_w12']=dict(best_grid_on_fit=bg,best_grid_w12=G[bg][1],best_whole_on_fit=bw,best_whole_w12=out['whole_w12'][bw],
  standing_pick_rating025_pffytd0_w12=G['0.25/0'][1],hindsight_best_grid_w12=min(G,key=lambda k:G[k][1]))
def favframe(R):
    v=[]
    for r in R:
        p=-r['model_home_spread']; s=1 if p>0 else -1
        v.append(s*(p-r['actual_home_margin']))
    return round(st.mean(v),2)
def mfav(R):
    v=[]
    for r in R:
        p=-r['close_spread']; s=1 if p>0 else -1
        v.append(s*(p-r['actual_home_margin']))
    return round(st.mean(v),2)
out['fav_overproj_w12']=favframe(wk); out['fav_overproj_pool']=favframe(pool); out['mkt_fav_overproj_w12']=mfav(wk)
out['mean_abs_model_w12']=round(st.mean(abs(r['model_home_spread']) for r in wk),2); out['mean_abs_close_w12']=round(st.mean(abs(r['close_spread']) for r in wk),2)
out['mean_abs_model_pool']=round(st.mean(abs(r['model_home_spread']) for r in pool),2); out['mean_abs_close_pool']=round(st.mean(abs(r['close_spread']) for r in pool),2)
def bucket(R):
    B={}
    for name,lo,hi in [('<3',0,3),('3-8',3,8),('8+',8,99)]:
        S=[r for r in R if lo<=abs(r['model_vs_market_spread_gap'])<hi]
        B[name]=dict(n=len(S),beat=sum(r['model_abs_error']<r['market_abs_error'] for r in S),model_mae=round(st.mean(r['model_abs_error'] for r in S),2) if S else None,mkt_mae=round(st.mean(r['market_abs_error'] for r in S),2) if S else None)
    return B
out['gap_w12_locked']=bucket(wk); out['gap_pool_w2_w12_locked']=bucket(pool)
nn=[r for r in pool if not r.get('neutral') and comp(r,'hfa')>0]
out['home_margin_nonneutral']=dict(n=len(nn),mean=round(st.mean(r['actual_home_margin'] for r in nn),2))
nnw=[r for r in wk if not r.get('neutral')]
out['home_w12']=dict(n=len(nnw),wins=sum(r['actual_home_margin']>0 for r in nnw),mean=round(st.mean(r['actual_home_margin'] for r in nnw),2))
def inj_help(R):
    h=0;n=0;big=[]
    for r in R:
        i=comp(r,'injury')
        if abs(i)<0.01: continue
        n+=1; e1=abs(pm(r)-r['actual_home_margin']); e0=abs(pm(r,'injury',0)-r['actual_home_margin'])
        if e1<e0: h+=1
        if abs(i)>=1.5: big.append((r['wk'],r['game'],i,round(e0-e1,2)))
    return dict(n=n,helped=h,big_terms=big)
out['inj_w12']=inj_help(wk); out['inj_pool']=inj_help(pool)
big=out['inj_pool']['big_terms']; out['inj_pool_big_helped']=f"{sum(1 for x in big if x[3]>0)}/{len(big)}"
# injury scale fit vs blind
out['injury_scale']={f'x{x}':dict(fit=mae(fit,lambda r,x=x:pm(r,'injury',x)),w12=mae(wk,lambda r,x=x:pm(r,'injury',x)),pool=mae(pool,lambda r,x=x:pm(r,'injury',x))) for x in (1,0.75,0.5,0)}
def bigonly(r,x=0.5):
    i=comp(r,'injury'); return pm(r)-(1-x)*i if abs(i)>=1.5 else pm(r)
out['injury_scale']['big_only_x0.5']=dict(fit=mae(fit,bigonly),w12=mae(wk,bigonly),pool=mae(pool,bigonly))
# per-week injury helped
pw={}
for w in range(2,13):
    R=[r for r in pool if r['wk']==w]; ih=inj_help(R); pw[w]=f"{ih['helped']}/{ih['n']}"
out['inj_helped_by_week']=pw
def hfa(r,h):
    if r.get('neutral') or comp(r,'hfa')==0: return pm(r)
    return pm(r)-comp(r,'hfa')+h
out['hfa_scan']={f'h{h}':dict(fit=mae(fit,lambda r,h=h:hfa(r,h)),w12=mae(wk,lambda r,h=h:hfa(r,h)),pool=mae(pool,lambda r,h=h:hfa(r,h))) for h in (2,1.5,1,0.5)}
# shrunk base injury
def sb(r,inj=1.0): return pm(r)-0.75*comp(r,'prior')-comp(r,'pff_ytd')-(1-inj)*comp(r,'injury')
out['shrunk']={'pool':{f'injury_x{x}':mae(pool,lambda r,x=x:sb(r,x)) for x in (1,0.5,0)},'w12':{f'injury_x{x}':mae(wk,lambda r,x=x:sb(r,x)) for x in (1,0.5,0)}}
out['w12_helped_shrunk']=sum(abs(sb(r)-r['actual_home_margin'])<abs(sb(r,0)-r['actual_home_margin']) for r in wk if abs(comp(r,'injury'))>0.01)
out['w12_rows']={r['game']:dict(inj=comp(r,'injury'),live_err=round(abs(pm(r)-r['actual_home_margin']),2),no_inj_err=round(abs(pm(r,'injury',0)-r['actual_home_margin']),2),half_inj_err=round(abs(pm(r,'injury',0.5)-r['actual_home_margin']),2)) for r in wk}
out['w12_signed_home']=round(st.mean(pm(r)-r['actual_home_margin'] for r in wk),2)
out['w12_mkt_signed_home']=round(st.mean(r['market_signed_error'] for r in wk),2)
json.dump(out,open(f'{OUT}/w12_abl.json','w'),indent=1); print(json.dumps(out,indent=0))
