# Palette con la sezione aurea, in OKLCH: accento = base + 137.508° (angolo aureo), luminosità e croma per potenze di phi.
import math, json
PHI=(1+5**.5)/2; GA=360/PHI**2  # 137.508
def oklch_hex(L,C,h):
    for _ in range(60):
        a=C*math.cos(math.radians(h)); b=C*math.sin(math.radians(h))
        l_=L+0.3963377774*a+0.2158037573*b; m_=L-0.1055613458*a-0.0638541728*b; s_=L-0.0894841775*a-1.2914855480*b
        l,m,s=l_**3,m_**3,s_**3
        r=4.0767416621*l-3.3077115913*m+0.2309699292*s; g=-1.2684380046*l+2.6097574011*m-0.3413193965*s; bb=-0.0041960863*l-0.7034186147*m+1.7076147010*s
        if all(-1e-4<=x<=1+1e-4 for x in (r,g,bb)): break
        C*=0.97  # fuori gamut: riduci il croma, non la luminosità
    f=lambda x: 12.92*x if x<=0.0031308 else 1.055*x**(1/2.4)-0.055
    return '#'+''.join(f'{round(max(0,min(1,f(x)))*255):02x}' for x in (r,g,bb))
# scala di luminosità aurea
Lv={'velo':1/PHI**4,'cupo':1/PHI**3.5,'fondo':1/PHI**3,'sup':1/PHI**2.75,'ril':1/PHI**2.5,'cresta':1/PHI**2.25,'monte':1/PHI**2,
    'prim':1-1/PHI**2.5,'prim_ch':1-1/PHI**4,'acc':1-1/PHI**3.5,'acc_ch':1-1/PHI**5,'grigio':1-1/PHI**3,'ink':1-1/PHI**6}
def palette(h, cprim=0.16):
    a=(h+GA)%360
    c0=cprim/PHI**3  # croma dei fondi: 0.236 del principale
    P={
     '--velo':oklch_hex(Lv['velo'],c0*.8,h),'--cupo':oklch_hex(Lv['cupo'],c0,h),'--esterno':oklch_hex(Lv['cupo'],c0,h),
     '--navy':oklch_hex(Lv['fondo'],c0,h),'--navy-2':oklch_hex(Lv['sup'],c0*1.1,h),'--navy-3':oklch_hex(Lv['ril'],c0*1.25,h),
     '--rilievo':oklch_hex(Lv['cresta'],c0*1.6,h),'--cresta':oklch_hex(Lv['cresta'],c0*1.3,h),'--monte':oklch_hex(Lv['monte'],c0*1.5,h),
     '--oro':oklch_hex(Lv['prim'],cprim,h),'--oro-chiaro':oklch_hex(Lv['prim_ch'],cprim/PHI,h),
     '--accento':oklch_hex(Lv['acc'],cprim*1.05,a),'--accento-chiaro':oklch_hex(Lv['acc_ch'],cprim/PHI,a),
     '--crema':oklch_hex(Lv['ink'],c0*.6,h),'--testo-forte':oklch_hex(0.975,c0*.4,h),'--testo-2':oklch_hex(0.93,c0*.6,h),
     '--testo-3':oklch_hex(0.88,c0*.8,h),'--testo-4':oklch_hex(0.82,c0,h),'--azzurro':oklch_hex(0.86,c0*2,a),
     '--grigio':oklch_hex(Lv['grigio'],c0*1.2,h),
    }
    return P
OPZ={'A':('Vino e lime',352),'B':('Ossido e giada',32),'C':('Oliva e cobalto',112)}
out={k:{'nome':n,'h':h,'acc_h':round((h+GA)%360,1),'vars':palette(h)} for k,(n,h) in OPZ.items()}
json.dump(out,open(__file__.replace('aurea.py','palette.json'),'w'),indent=1)
for k,v in out.items(): print(k,v['nome'],v['h'],'→',v['acc_h'],{x:v['vars'][x] for x in ('--navy','--navy-2','--oro','--accento','--crema','--grigio')})

# --- v15 (21/12/2026): "Vino e lime" sa di femminile. Coppia sull'angolo aureo, lontana dalla zona rosa (330°-30° in OKLCH):
# fondo e accento sulla tinta hb (fondo quasi grafite), principale su hp = hb ± 137.5.
def palette2(hb, hp, Lp, cp, La, ca, cfondo=0.012):
    c0=cfondo
    return {
     '--velo':oklch_hex(Lv['velo'],c0*.8,hb),'--cupo':oklch_hex(Lv['cupo'],c0,hb),'--esterno':oklch_hex(Lv['cupo'],c0,hb),
     '--navy':oklch_hex(Lv['fondo'],c0,hb),'--navy-2':oklch_hex(Lv['sup'],c0*1.1,hb),'--navy-3':oklch_hex(Lv['ril'],c0*1.25,hb),
     '--rilievo':oklch_hex(Lv['cresta'],c0*1.6,hb),'--cresta':oklch_hex(Lv['cresta'],c0*1.3,hb),'--monte':oklch_hex(Lv['monte'],c0*1.5,hb),
     '--oro':oklch_hex(Lp,cp,hp),'--oro-chiaro':oklch_hex(min(.95,Lp+(1-Lp)/PHI),cp/PHI,hp),
     '--accento':oklch_hex(La,ca,hb),'--accento-chiaro':oklch_hex(min(.95,La+(1-La)/PHI),ca/PHI,hb),
     '--crema':oklch_hex(Lv['ink'],c0*.5,hb),'--testo-forte':oklch_hex(0.975,c0*.3,hb),'--testo-2':oklch_hex(0.93,c0*.5,hb),
     '--testo-3':oklch_hex(0.88,c0*.7,hb),'--testo-4':oklch_hex(0.82,c0*.9,hb),'--azzurro':oklch_hex(0.84,ca*.55,hb),
     '--grigio':oklch_hex(Lv['grigio'],c0*1.6,hb),
    }
OPZ2={  # nome, tinta fondo/accento, verso dell'angolo aureo, luminosità e croma di principale e accento
 'A':('Acciaio e rosso corsa',245,1,0.64,0.21,0.84,0.09),
 'B':('Grafite e giallo',237.5,-1,0.88,0.17,0.74,0.13),
 'C':('Indaco e smeraldo',282.5,-1,0.76,0.17,0.80,0.11),
}
out2={}
for k,(n,hb,verso,Lp,cp,La,ca) in OPZ2.items():
    hp=(hb+verso*GA)%360; out2[k]={'nome':n,'h_fondo':hb,'h_principale':round(hp,1),'vars':palette2(hb,hp,Lp,cp,La,ca)}
json.dump(out2,open(__file__.replace('aurea.py','v15.json'),'w'),indent=1)
for k,v in out2.items(): print(k,v['nome'],v['h_fondo'],'±137.5 =',v['h_principale'],{x:v['vars'][x] for x in ('--navy','--navy-2','--oro','--accento','--azzurro','--crema','--grigio')})
