#!/usr/bin/env python3
"""ECEN 350 final-exam notecard: every number on the card is computed here.

    python3 verify_350.py          # prints each value; exits non-zero if a check fails

Conventions are the course's (Equation Sheets 1 and 2): VBE = 0.7 V, IC ~ IE, r'e = 25 mV/IE,
beta (not beta+1), VBE current limit 0.66 V, Sah's equations for MOSFETs.
CHK(name, value, lo, hi) asserts a homework hint range or an answer-key value.
"""
import math, itertools, sys
from fractions import Fraction as F

FAIL = []
VALS = {}
def par(*r):
    return 1.0 / sum(1.0 / x for x in r)
def show(name, val, unit=''):
    VALS[name] = val
    if isinstance(val, float):
        print('  %-34s %.6g %s' % (name, val, unit))
    else:
        print('  %-34s %s %s' % (name, val, unit))
    return val
def CHK(name, val, lo, hi):
    ok = lo <= val <= hi
    print('  %-34s %.6g   in [%g, %g]  %s' % ('check ' + name, val, lo, hi, 'OK' if ok else 'BAD'))
    if not ok: FAIL.append(name)
def NEAR(name, val, ref, rel=5e-4):
    ok = abs(val - ref) <= rel * max(abs(ref), 1e-30)
    print('  %-34s %.6g   vs %g  %s' % ('check ' + name, val, ref, 'OK' if ok else 'BAD'))
    if not ok: FAIL.append(name)
def sec(t):
    print('\n== ' + t)

E24 = [1.0, 1.1, 1.2, 1.3, 1.5, 1.6, 1.8, 2.0, 2.2, 2.4, 2.7, 3.0, 3.3, 3.6, 3.9, 4.3, 4.7, 5.1, 5.6, 6.2, 6.8, 7.5, 8.2, 9.1]
E12 = [10, 12, 15, 18, 22, 27, 33, 39, 47, 56, 68, 82]
def e24_all(lo=0.1, hi=1e7):
    out = []
    d = -1
    while 10 ** d <= hi * 10:
        for m in E24:
            v = round(m * 10 ** d, 10)
            if lo <= v <= hi: out.append(v)
        d += 1
    return out
def nearest_e24(x):
    c = sorted(e24_all(x / 12, x * 12), key=lambda v: abs(v - x))
    return c[0], c[1]
def next_up(x, series):
    d = 10 ** math.floor(math.log10(x) - 1)
    for k in range(-1, 3):
        for m in series:
            v = m * d * 10 ** k / 1.0
            if v >= x - 1e-12: return v

# ------------------------------------------------------------------ BJT characterization HW
sec('HW BJT characterization (LTspice values from the lesson answer key)')
show('beta_dc = 31.04 mA / 106.6 uA', 31.04e-3 / 106.6e-6); CHK('beta_dc', VALS['beta_dc = 31.04 mA / 106.6 uA'], 290, 294)
b = show('beta_ac npn = (55.22-29.23)mA/100uA', (55.22e-3 - 29.23e-3) / 100e-6); CHK('beta_ac npn', b, 255, 265)
b = show('beta_ac pnp = (38.20-19.90)mA/100uA', (38.20e-3 - 19.90e-3) / 100e-6); CHK('beta_ac pnp', b, 178, 188)
show('alpha for beta=100', 100 / 101.0); show('alpha for beta=50', 50 / 51.0); show('alpha for beta=400', 400 / 401.0)
show('beta for alpha=0.96', 0.96 / 0.04)
show('alpha 0.99 -> beta', 0.99 / 0.01)
show('+60 mV factor at VT=25.9mV', math.exp(0.060 / 0.0259))
show('VT = kT/q at 20 C (mV)', 1.38e-23 * 293.15 / 1.6e-19 * 1e3)
show('VT = kT/q at 27 C (mV)', 1.38e-23 * 300.15 / 1.6e-19 * 1e3)

# ------------------------------------------------------------------ BJT calculations HW (statements from the lesson; filled in below once known)
sec('HW BJT calculations (statements from the lesson page; VBE = 0.7 V)')
IB = show('P1 IB = (3-0.7)/100k', (3 - 0.7) / 100e3, 'A'); CHK('P1 uA', IB * 1e6, 20, 30)
IB = (2.7 - 0.7) / 100e3; IC = show('P2 IC = 100*(2.7-0.7)/100k', 100 * IB, 'A'); CHK('P2 mA', IC * 1e3, 1.8, 2.2); show('P2 VCE = 5-IC*1k', 5 - IC * 1e3, 'V')
IB = show('P3 IB = (3-0.7)/51k', (3.0 - 0.7) / 51e3, 'A'); CHK('P3 IB uA', IB * 1e6, 40, 50)
IC = show('P3 IC = 53*IB', 53 * IB, 'A'); Vo = show('P3 Vout = 5-IC*2k', 5 - IC * 2e3, 'V'); NEAR('P3 Vout', Vo, 0.2196, 2e-3)
show('P3 IC(max) with 0.2 V', (5 - 0.2) / 2e3, 'A'); show('P3 IC(max) with 0.3 V', (5 - 0.3) / 2e3, 'A'); show('P3 break-even beta (0.2 V)', (5 - 0.2) / 2e3 / IB); show('P3 break-even beta (0.3 V)', (5 - 0.3) / 2e3 / IB)
IB = show('P4 IB = (3.7-0.7)/100k', 3.0 / 100e3, 'A'); CHK('P4 IB uA', IB * 1e6, 25, 35); show('P4 Vout = 5-100*IB*1k', 5 - 100 * IB * 1e3, 'V')
IB = show('P5 |IB| = (5-0.7)/100k', 4.3 / 100e3, 'A'); CHK('P5 uA', IB * 1e6, 40, 50)
IB = (4.7 - 0.7) / 100e3; IC = show('P6 |IC| = 110*(4.7-0.7)/100k', 110 * IB, 'A'); CHK('P6 mA', IC * 1e3, 4.2, 4.6); show('P6 VEC = 4.7-|IC|*1k', 4.7 - IC * 1e3, 'V')
IB = show('P7 |IB| = 4.3/200k', 4.3 / 200e3, 'A'); CHK('P7 uA', IB * 1e6, 18, 25); Vo = show('P7 Vout = 95*IB*1k', 95 * IB * 1e3, 'V'); show('P7 VEC', 5 - Vo, 'V')
IB = show('P8 |IB| = 4.0/100k', 4.0 / 100e3, 'A'); CHK('P8 uA', IB * 1e6, 30, 50); Vo = show('P8 active guess Vout = 60*IB*1.91k', 60 * IB * 1.91e3, 'V'); show('P8 VEC of the guess', 4.7 - Vo, 'V')
show('P8 saturated Vout (0.2 V)', 4.7 - 0.2, 'V'); show('P8 IC at 4.5 V', 4.5 / 1.91e3, 'A'); show('P8 forced beta', 4.5 / 1.91e3 / IB)
show('unloaded bypassed gain = IE*RC/25mV (HW1)', 0.00221146 * 2700 / 0.025)
show('RDS(on) from test point (VGS-VT)/(2ID) = 2.1/132', 2.1 / 132, 'ohm')
show('n-ch at 0.2 V exact R = 1/(bn(3-0.1))', 1 / ((1 / 9.0) * 2.9), 'ohm')
show('coupling: fraction through at XC=0.1R', 1 / (1 + 0.1 ** 2) ** 0.5)
show('project: 19.64 - 6', 19.64 - 6, 'V'); show('2/(19.64-6)', 2 / 13.64, 'A')
show('test loads 6V at 30/60/90/100% of Icalc', [round(6 / (k * 0.140426), 1) for k in (0.3, 0.6, 0.9, 1.0)])
show('swamped gain if rpe doubles', -2629.02 / (2 * 10.4858 + 120)); show('change %', (2629.02 / (2 * 10.4858 + 120)) / 20.1479 * 100 - 100)

# ------------------------------------------------------------------ LED and relay drivers
sec('HW BJT LED and relay driver')
R2 = show('npn R2 = (5-3.2-0)/20mA', (5 - 3.2 - 0) / 20e-3, 'ohm'); print('   nearest E24:', nearest_e24(R2))
IB = show('IB = 20mA/10', 20e-3 / 10, 'A')
R1 = show('npn R1 = (3.3-0.7)/2mA', (3.3 - 0.7) / IB, 'ohm'); print('   nearest E24:', nearest_e24(R1))
show('npn check IC with 91 ohm', (5 - 3.2) / 91 * 1e3, 'mA')
R2p = show('pnp R2 = (5-0-2.7)/20mA', (5 - 0 - 2.7) / 20e-3, 'ohm'); print('   nearest E24:', nearest_e24(R2p))
show('pnp IC with 110', 2.3 / 110 * 1e3, 'mA'); show('pnp IC with 120', 2.3 / 120 * 1e3, 'mA')
R1p = show('pnp R1 = (5-0.7-0)/2mA', (5 - 0.7 - 0) / IB, 'ohm'); print('   nearest E24:', nearest_e24(R1p))
show('pnp IB with 2.2k', 4.3 / 2200 * 1e3, 'mA'); show('pnp IB with 2.0k', 4.3 / 2000 * 1e3, 'mA')
Ics = show('relay IC_sat = 12/800', 12 / 800.0, 'A')
R1r = show('relay R1 = (3.3-0.7)/(IC_sat/10)', (3.3 - 0.7) / (Ics / 10), 'ohm'); print('   nearest E24:', nearest_e24(R1r))
show('relay IB with 1.8k', 2.6 / 1800 * 1e3, 'mA'); show('forced beta with 1.8k', Ics / (2.6 / 1800))
show('relay coil power 12V*15mA', 12 * Ics, 'W')
show('flyback clamp 12+0.7', 12.7, 'V')
show('sim beta 19.38/1.935', 19.38 / 1.935)
show('LED P = 3.2*20mA', 3.2 * 0.02, 'W'); show('R2 P = 20mA^2*91', 0.02 ** 2 * 91, 'W')
# review slides 12/13: CE switch: output within 0.3 V of the rail for IC < 20 mA

# ------------------------------------------------------------------ BJT amplifier HW1
sec('HW BJT Amplifier 1')
Req = show('Req = 13k||1k', par(13e3, 1e3), 'ohm')
f = show('f_min = 1/(2pi C 0.1Req), C=47u', 1 / (2 * math.pi * 47e-6 * 0.1 * Req), 'Hz'); CHK('f_min<100', f, 0, 100); NEAR('f_min key', f, 36.47, 1e-3)
C = show('C3 > 1/(2pi 20 (0.1*1k))', 1 / (2 * math.pi * 20 * 100), 'F'); CHK('C3>50uF', C * 1e6, 50, 1e9); NEAR('C3 key', C * 1e6, 79.58, 1e-3)
print('   next standard 10%% value up:', [c for c in E12 if c >= C * 1e6][0], 'uF')
show('XC of 82u at 20 Hz', 1 / (2 * math.pi * 20 * 82e-6), 'ohm')
show('XC of 47u at 36.47 Hz', 1 / (2 * math.pi * 36.47 * 47e-6), 'ohm')
VB = show('VB = 15*620/(3600+620)', 15 * 620 / (3600 + 620.0), 'V')
IE = show('IE = (VB-0.7)/680', (VB - 0.7) / 680, 'A')
rc = show('rc = 2.7k||100k', par(2700, 100e3), 'ohm')
rpe = show("r'e = 25mV/IE", 0.025 / IE, 'ohm')
Av = show("Av = -rc/r'e", -rc / rpe); CHK('Av', Av, -240, -225)
NEAR('VB', VB, 2.204, 1e-3); NEAR('IE', IE, 2.212e-3, 1e-3); NEAR('rc', rc, 2629, 1e-3); NEAR('rpe', rpe, 11.30, 1e-3); NEAR('Av', Av, -232.6, 1e-3)
show('VE', VB - 0.7, 'V'); VC = show('VC = 15 - IE*2.7k', 15 - IE * 2700, 'V'); show('VCE', VC - (VB - 0.7), 'V')
show('stiff test: R2=620 <= 0.01*300*680', 0.01 * 300 * 680, 'ohm')
show('Av without C3: -rc/(rpe+680)', -rc / (rpe + 680))
show('Av unloaded (RL=inf): -2700/rpe', -2700 / rpe)
show('|Av| dB', 20 * math.log10(-Av), 'dB')
show('Zin(base)=300*rpe', 300 * rpe, 'ohm'); show('Zin = 3.6k||620||Zin(base)', par(3600, 620, 300 * rpe), 'ohm')
show('vout for 1 mVpp in', -Av * 1e-3, 'Vpp')

# ------------------------------------------------------------------ BJT amplifier HW2
sec('HW BJT Amplifier 2 (swamped)')
VB = show('VB = 16*560/(3300+560)', 16 * 560 / (3300 + 560.0), 'V')
VE = show('VE', VB - 0.7, 'V')
IE = show('IE = VE/(120+560)', VE / 680, 'A')
rpe = show("r'e", 0.025 / IE, 'ohm')
rc = show('rc', par(2700, 100e3), 'ohm')
Av = show("Av = -rc/(r'e+120)", -rc / (rpe + 120))
Zb = show("Zin(base) = 300(r'e+120)", 300 * (rpe + 120), 'ohm')
Zin = show('Zin = 3.3k||560||Zin(base)', par(3300, 560, Zb), 'ohm'); CHK('Zin', Zin, 460, 480)
NEAR('rpe', rpe, 10.486, 1e-3); NEAR('Av', Av, -20.148, 1e-3); NEAR('Zin', Zin, 472.97, 1e-3); NEAR('Zb', Zb, 39.15e3, 1e-3)
show('approx -rc/re', -rc / 120)
show('R1||R2 alone', par(3300, 560), 'ohm')
show('Av if re were bypassed too', -rc / rpe)
show('pi model Av = -beta rc/Rin', -100 * 1000 / 1000.0)
show('pi model: ib = 1mV/1k', 1e-3 / 1e3, 'A'); show('ic = 100 ib', 100 * 1e-6, 'A'); show('vout = -ic*1k', -100e-6 * 1e3, 'V')

# ------------------------------------------------------------------ BJT amplifier lab
sec('BJT Amplifier Lab')
VB = show('VB = 15*680/(3900+680)', 15 * 680 / (3900 + 680.0), 'V')
IE = show('IE = (VB-0.7)/(220+360)', (VB - 0.7) / 580, 'A')
rc = show('rc = 2.4k||100k', par(2400, 100e3), 'ohm')
rpe = show("r'e", 0.025 / IE, 'ohm')
Av = show('Av', -rc / (rpe + 220)); show('|Av| dB', 20 * math.log10(-Av), 'dB')
NEAR('lab VB', VB, 2.23, 3e-3); NEAR('lab IE', IE, 2.63e-3, 3e-3); NEAR('lab rc', rc, 2343.8, 1e-3); NEAR('lab rpe', rpe, 9.5, 3e-3); NEAR('lab Av', Av, -10.2, 3e-3)
for fq, vi, vo in [(10, .230, .872), (100, .230, 2.01), (1e3, .247, 2.32), (30e3, .230, 2.37), (1e6, .247, 2.19), (10e6, .232, .728)]:
    print('   f=%g: |Av| = %.2f = %.2f dB' % (fq, vo / vi, 20 * math.log10(vo / vi)))
show('-3 dB ratio', 10 ** (-3 / 20.0)); show('1/sqrt2', 1 / math.sqrt(2)); show('20log(0.707)', 20 * math.log10(0.707))
show('20 dB ratio', 10 ** (20 / 20.0)); show('6 dB ratio', 10 ** (6 / 20.0)); show('40 dB ratio', 10 ** 2.0); show('20log(2)', 20 * math.log10(2)); show('20log(10)', 20.0)
show('midband minus 3 dB (dB)', 20.2 - 3); show('|Av| at -3 dB = 10.2*0.707', 10.2 * 0.7071)
# coupling corner estimates for the lab amp (my own extra): input side sees Zin, C1 = 47u
Zb = 300 * (rpe + 220)
show('lab Zin (beta 300)', par(3900, 680, Zb), 'ohm')
show('lab C3 good-bypass f: XC<0.1*360', 1 / (2 * math.pi * 22e-6 * 36), 'Hz')

# ------------------------------------------------------------------ Additional BJT circuits
sec('HW Additional BJT circuits')
re1 = show('re1 = 2.7k||360', par(2700, 360), 'ohm')
IE = show('IE = (6.1-0.7)/2.7k', (6.1 - 0.7) / 2700, 'A')
rpe = show("r'e1", 0.025 / IE, 'ohm')
Zin = show("Zin = 110(r'e+re)", 110 * (rpe + re1), 'ohm')
Av = show("Av = re/(r'e+re)", re1 / (rpe + re1)); CHK('Av follower', Av, 0.95, 0.99)
NEAR('re1', re1, 317.6, 1e-3); NEAR('Zin', Zin, 36.32e3, 1e-3); NEAR('Av', Av, 0.9621, 1e-3)
re2 = show('re2 = 1.5k||150', par(1500, 150), 'ohm')
IE2 = show('IE2 = (5.9-0.7)/1.5k', (5.9 - 0.7) / 1500, 'A')
rpe2 = show("r'e2", 0.025 / IE2, 'ohm')
Acc = show('A_CC', re2 / (rpe2 + re2))
At = show('A_total = -144*A_CC', -144 * Acc); CHK('|A_total|', -At, 132, 142)
NEAR('re2', re2, 136.4, 1e-3); NEAR('rpe2', rpe2, 7.212, 1e-3); NEAR('Acc', Acc, 0.9498, 1e-3); NEAR('At', At, -136.8, 1e-3)
show('CE stage loaded directly by 150: rc = 3.9k||150', par(3900, 150), 'ohm')
show("Q2 Zin(base) with beta 300 = 300(r'e2+re2)", 300 * (rpe2 + re2), 'ohm')
Vo = show('Darlington Vout = 8-1.4', 8 - 1.4, 'V'); IE2 = show('IE2 = 6.6/10', Vo / 10, 'A')
IB2 = show('IB2 = IE2/120', IE2 / 120, 'A'); IB1 = show('Iin = IB1 = IB2/120', IB2 / 120, 'A'); NEAR('Iin', IB1, 45.83e-6, 1e-3)
show('beta_total', 120 * 120); show('Iin exact (b+1)', IE2 / 121 / 121, 'A')
show('Darlington P in Q2 = (12-6.6)*0.66', (12 - 6.6) * 0.66, 'W')
Vout = show('regulator Vout = 4(1+10k/20k)', 4.0 * (1 + 10e3 / 20e3), 'V')
IL = show('I_Rload', Vout / 10, 'A'); Idiv = show('I_div = 6/30k', Vout / 30e3, 'A')
Io = show('I_out U1 = IL/(80*110)', IL / (80 * 110), 'A'); CHK('Iout uA', Io * 1e6, 65, 75)
Io2 = show('with divider current', (IL + Idiv) / (80 * 110), 'A'); NEAR('Io key', Io2, 68.20e-6, 1e-3)
show('U1 output voltage = Vout+1.4', Vout + 1.4, 'V'); show('pass transistor P = (12-6)*0.6', (12 - 6) * 0.6, 'W')
show('beta_total 80*110', 80 * 110)
show('VBE limit example: 0.66/1.0', 0.66 / 1.0, 'A'); show('0.66/4.3', 0.66 / 4.3, 'A'); show('0.66/3.3', 0.66 / 3.3, 'A'); show('0.66/0.2A', 0.66 / 0.2, 'ohm')

# ------------------------------------------------------------------ Differential amplifier HW
sec('HW Differential amplifier')
R1 = show('mirror R1 = (12-0.7)/100uA', (12 - 0.7) / 100e-6, 'ohm'); CHK('R1 kohm', R1 / 1e3, 100, 120)
IQ3 = show('IQ3 = (10+10-0.7)/12k', (20 - 0.7) / 12e3, 'A')
IQ2 = show('IQ2 = IQ3/2', IQ3 / 2, 'A')
rpe = show("r'e2", 0.025 / IQ2, 'ohm')
Av = show("Av = RC/(2r'e)", 10e3 / (2 * rpe)); dB = show('Av dB', 20 * math.log10(Av), 'dB'); CHK('Av dB', dB, 40, 46)
show('VE (bases at 0)', -0.7, 'V'); show('VC2 = 10 - IQ2*10k', 10 - IQ2 * 10e3, 'V')
show('Av shortcut RC*IT/(4*25mV)', 10e3 * IQ3 / (4 * 0.025))
Ib = show('pnp: I = (12-0.7+12)/10k', (12 - 0.7 + 12) / 10e3, 'A'); IQ1 = show('IQ1', Ib / 2, 'A'); CHK('IQ1 mA', IQ1 * 1e3, 1.0, 1.2)
show("pnp r'e", 0.025 / IQ1, 'ohm')
I5 = show('IQ5 = (12-0.7+12)/36k', 23.3 / 36e3, 'A'); IE2 = show('IE2 = IQ5/2', I5 / 2, 'A')
IB2 = show('IB2 = IE2/150', IE2 / 150, 'A'); IB1 = show('IB1 = IB2/150', IB2 / 150, 'A'); CHK('IB1 nA', IB1 * 1e9, 10, 20)
cm = show('CMRR = 10^(86/20)', 10 ** (86 / 20.0)); Av = show('Av = CMRR*0.03', cm * 0.03); CHK('Av', Av, 550, 650)
show('Av dB', 20 * math.log10(Av)); show('Acm dB', 20 * math.log10(0.03)); show('86 = AvdB - AcmdB', 20 * math.log10(Av) - 20 * math.log10(0.03))
show('CMRR 100 dB ratio', 10 ** 5.0); show('CMRR 60 dB', 10 ** 3.0); show('20log(1000)', 60.0)

# ------------------------------------------------------------------ MOSFET
sec('Review slides MOSFET examples')
for v in [0, 1, 2, 3, 4, 5]:
    idd = 0 if v < 0.9 else 200e-6 / 2 * (v - 0.9) ** 2
    print('   VDS=VGS=%d: ID = %.4g uA' % (v, idd * 1e6))
bn = show('2N7000 beta_n = 2*0.6/(4.5-2.1)^2', 2 * 0.6 / (4.5 - 2.1) ** 2, 'A/V2'); NEAR('208e-3', bn, 0.208, 3e-3)
ID = show('Ex3 ID = 40m[(2.5)(.25)-.25^2/2]', 40e-3 * (2.5 * 0.25 - 0.25 ** 2 / 2), 'A'); NEAR('23.8 mA', ID, 23.8e-3, 3e-3)
R = show('Ex3 RDS = .25/ID', 0.25 / ID, 'ohm'); NEAR('10.5', R, 10.5, 3e-3)
show('Ex3 P = ID^2 R (W)', ID ** 2 * R, 'W'); show('Ex3 P = VDS*ID', 0.25 * ID, 'W'); show('slide used 10.5 and 23.8mA', (23.8e-3) ** 2 * 10.5, 'W')
bp = show('BSS84 beta_p = 2*.6/(5-1.7)^2', 2 * 0.6 / (5 - 1.7) ** 2, 'A/V2'); NEAR('110e-3', bp, 0.110, 3e-3)
ID = show('pEx2 |ID| = 20m[(2.5)(.25)-.25^2/2]', 20e-3 * (2.5 * 0.25 - 0.25 ** 2 / 2), 'A'); NEAR('11.9 mA', ID, 11.9e-3, 3e-3)
show('pEx2 RDS', 0.25 / ID, 'ohm')
show('Ex3 RDS approx 1/(beta*Vov)', 1 / (40e-3 * 2.5), 'ohm')

sec('HW MOSFET 2')
bn = show('beta_n = 2(.5)/(5-2)^2', 2 * 0.5 / 9.0, 'A/V2')
ID = show('ID ohmic = bn[(3)(.2)-.02]', bn * (3 * 0.2 - 0.2 ** 2 / 2), 'A')
R = show('RDS(on)', 0.2 / ID, 'ohm'); CHK('RDSon n', R, 2.5, 3.5)
show('wrong: square law at VGS=5', bn / 2 * 9, 'A'); show('ratio', (bn / 2 * 9) / ID)
show('R1 implied = (5-0.2)/ID', (5 - 0.2) / ID, 'ohm'); show('P in M1 = .2*ID', 0.2 * ID, 'W')
show('RDS approx 1/(bn*3)', 1 / (bn * 3), 'ohm')
bp = show('beta_p = 2(.24)/9', 2 * 0.24 / 9.0, 'A/V2')
IDp = show('|ID| = bp[(3)(.2)-.02]', bp * (3 * 0.2 - 0.02), 'A')
Rp = show('RDS(on) p', 0.2 / IDp, 'ohm'); CHK('RDSon p', Rp, 6.3, 6.6)
show('ratio Rp/Rn', Rp / R); show('ratio bn/bp', bn / bp)
NEAR('bn', bn, 0.1111, 1e-3); NEAR('ID', ID, 64.44e-3, 1e-3); NEAR('R', R, 3.103, 1e-3); NEAR('bp', bp, 0.05333, 1e-3); NEAR('IDp', IDp, 30.93e-3, 1e-3); NEAR('Rp', Rp, 6.466, 1e-3)

sec('HW MOSFET 3')
Vin = show('Vin = 2+sqrt(2*.5/.12)', 2 + math.sqrt(2 * 0.5 / 0.12), 'V'); NEAR('Vin', Vin, 4.887, 1e-3)
show('wrong without 1/2', 2 + math.sqrt(0.5 / 0.12), 'V')
bn = show('AOTFL296L beta_n = 2*66/(5-2.9)^2', 2 * 66 / (5 - 2.9) ** 2, 'A/V2'); NEAR('bn', bn, 29.93, 1e-3)
R = show('RDS(on) = 1/(bn*2.1)', 1 / (bn * 2.1), 'ohm'); CHK('RDSon mohm', R * 1e3, 10, 20); NEAR('R', R * 1e3, 15.91, 1e-3)
P = show('Pmax = (175-25)/45', (175 - 25) / 45.0, 'W')
I5 = show('ID at VDS=5', P / 5, 'A'); CHK('ID', I5, 0.5, 1.0); show('ID at VDS=0.2', P / 0.2, 'A')
show('wrong: 175/45', 175 / 45.0, 'W')
show('at 16.67 A: I^2 R with 15.9 mohm', (P / 0.2) ** 2 * R, 'W')
ID = show('M4 ID = 4.5/51', 4.5 / 51, 'A'); Vov = show('Vov = sqrt(2ID/.2)', math.sqrt(2 * ID / 0.2), 'V')
VG = show('VGate = 4.5+1.5+Vov', 4.5 + 1.5 + Vov, 'V'); CHK('VGate', VG, 6.5, 7.5); NEAR('VGate', VG, 6.939, 1e-3)
show('M4 check saturation: VDS = 12-4.5', 12 - 4.5, 'V'); show('VGS-VT', Vov, 'V'); show('M4 P = 7.5*ID', 7.5 * ID, 'W')

sec('HW MOSFET 1 (LTspice)')
show('2N7002 VT', 1.567, 'V'); show('BSS84 VT', -2.156, 'V')

sec('HW Digital CMOS')
import itertools
def nand3(a, b, c): return 0 if (a and b and c) else 1
def nor3(a, b, c): return 0 if (a or b or c) else 1
for A, B in itertools.product([0, 1], repeat=2):
    pd = (A and B) or ((1 - A) and (1 - B))            # pull-down: (A series B) || (A' series B')
    pu = ((A == 0) or (B == 0)) and (((1 - A) == 0) or ((1 - B) == 0))   # pMOS on at 0
    assert bool(pd) != bool(pu)
    print('   B=%d A=%d  Out=%d' % (B, A, 0 if pd else 1))
show('NAND3 nMOS width (x W)', 3); show('NAND3 pMOS width (x W)', 2); show('NOR3 nMOS', 1); show('NOR3 pMOS', 3 * 2)
show('NAND2: n', 2); show('NAND2: p', 2); show('NOR2: n', 1); show('NOR2: p', 4); show('inverter p', 2)
show('Pdyn example: 10pF*1*3.3^2*1MHz', 10e-12 * 1 * 3.3 ** 2 * 1e6, 'W')
show('Pdyn 5V->3.3V factor', (3.3 / 5.0) ** 2)
show('Pdyn example 2: 20pF*1*5^2*10MHz', 20e-12 * 25 * 10e6, 'W')

# ------------------------------------------------------------------ Switched 12 V lab
sec('Switched 12 V Lab')
show('Va on = 12*5.1/(51+5.1)', 12 * 5.1 / 56.1, 'V'); show('VSG on', 12 - 12 * 5.1 / 56.1, 'V')
show('Q1 IB = (3.3-0.7)/100k', 2.6 / 100e3, 'A'); show('Q1 IC = 12/56.1k', 12 / 56.1e3, 'A'); show('forced beta', (12 / 56.1e3) / (2.6 / 100e3))
Il = show('Ilimit = 0.66/4.3', 0.66 / 4.3, 'A')
show('Q2 max IC = 12/5.1k', 12 / 5.1e3, 'A'); show('R5 for 200 mA', 0.66 / 0.2, 'ohm')
RDS = show('RDS in limit, shorted = 11.34/Il', 11.34 / Il, 'ohm'); P = show('P = 11.34*Il', 11.34 * Il, 'W')
show('TJ = 50+62.5P', 50 + 62.5 * P, 'C')
show('no limit: I = 12/0.6', 12 / 0.6, 'A'); show('P = 144/0.6', 144 / 0.6, 'W'); show('TJ', 50 + 62.5 * 240, 'C')
show('gate at 3.3: VSG', 12 - 3.3, 'V'); show('0.25W at 12V: I', 0.25 / 12, 'A')
show('normal on: drop at 115 mA with R5: 4.3*.115', 4.3 * 0.115, 'V'); show('measured 11.5 V at 100 ohm -> I', 11.5 / 100, 'A')
show('max safe P at TJ=150: (150-50)/62.5', (150 - 50) / 62.5, 'W')

# ------------------------------------------------------------------ Power supply project
sec('DC output power supply project (6 V design)')
P = show('Pmax = (175-50)/62.5', (175 - 50) / 62.5, 'W')
VDS = show('VDS = 21-0.7-0.66-6', 21 - 0.7 - 0.66 - 6.0, 'V')
Il = show('Ilimit = P/VDS', P / VDS, 'A'); NEAR('Ilimit', Il, 146.63e-3, 1e-3)
R5 = show('R5 = 0.66/Ilimit', 0.66 / Il, 'ohm'); print('   nearest E24:', nearest_e24(R5))
Ic = show('Icalc = 0.66/4.7', 0.66 / 4.7, 'A'); NEAR('Icalc', Ic, 140.43e-3, 1e-3)
show('Rbias2 min = (21-.7-2.5)/1mA', (21 - 0.7 - 2.5) / 1e-3, 'ohm'); show('Rbias2 max = (12-.7-2.5)/100uA', (12 - 0.7 - 2.5) / 100e-6, 'ohm')
show('I at 21 V, 39k', 17.8 / 39e3, 'A'); show('I at 12 V, 39k', 8.8 / 39e3, 'A')
show('Rf/R1 = 6/2.5-1', 6 / 2.5 - 1); Vo = show('Vout = 2.5(1+18/13)', 2.5 * (1 + 18.0 / 13), 'V'); show('error %', (Vo - 6) / 6 * 100)
show('IR1 = 2.5/13k', 2.5 / 13e3, 'A'); show('R1 max = 2.5/10uA', 2.5 / 10e-6, 'ohm'); show('R1 min = 2.5/1mA', 2.5 / 1e-3, 'ohm')
Cf = show('Cf = Icalc/(120*1.5)', Ic / (120 * 1.5), 'F'); NEAR('Cf', Cf * 1e6, 780.1, 1e-3)
show('VR at Icalc, 820u', Ic / (120 * 820e-6), 'V'); VR = show('VR at 0.9Icalc', 0.9 * Ic / (120 * 820e-6), 'V'); NEAR('VR', VR, 1.284, 1e-3)
show('ripple rejection 866mV/503uV', 866e-3 / 503e-6); show('dB', 20 * math.log10(866e-3 / 503e-6), 'dB')
show('40 dB ratio', 100.0)
show('measured limit 3.06/22', 3.06 / 22, 'A'); show('1.53/11', 1.53 / 11, 'A'); show('5.888/44', 5.888 / 44, 'A')
show('Pmax at 25C would be', (175 - 25) / 62.5, 'W')
show('LED turn-on: 12 + 1.8 (red LED)', 12 + 1.8, 'V')
show('P=V^2/R: 0.25W,100ohm -> V', math.sqrt(0.25 * 100), 'V')
show('M1 P when shorted at Icalc: (21-.7-.66)*Icalc', (21 - 0.7 - 0.66) * Ic, 'W')
show('TJ at Vout=6, Icalc: 50+62.5*13.64*Icalc', 50 + 62.5 * 13.64 * Ic, 'C')
for vo in (2.5, 5.0, 9.0):
    v = 21 - 0.7 - 0.66 - vo
    print('   Vout=%.1f: VDS=%.2f  Ilimit=%.1f mA  R5=%.3f ohm' % (vo, v, 2 / v * 1e3, 0.66 / (2 / v)))
# rectifier facts (Sheet 1)
show('Vpeak of 120 Vrms', 120 * math.sqrt(2), 'V'); show('full-wave Vavg = 0.637Vp', 2 / math.pi); show('Vrms = 0.707 Vp', 1 / math.sqrt(2))
show('21 V peak -> Vrms', 21 / math.sqrt(2), 'V')

# ------------------------------------------------------------------ toolkit
sec('Toolkit')
show('XC 1uF at 1 kHz', 1 / (2 * math.pi * 1e3 * 1e-6), 'ohm'); show('XC 47uF at 60 Hz', 1 / (2 * math.pi * 60 * 47e-6), 'ohm')
show('divider 15V 3.6k/620', 15 * 620 / 4220.0, 'V')
show('10k||10k', par(10e3, 10e3)); show('1k||100k', par(1e3, 100e3)); show('2.7k||100k', par(2700, 1e5))
show('non-inverting 1+18k/2k', 1 + 18 / 2.0); show('inverting -10k/1k', -10.0)
show('astable RC = 100k*10u', 100e3 * 10e-6, 's'); show('0.69RC', 0.693 * 1.0, 's'); show('period ~1.39RC', 2 * 0.693, 's')
show('LED resistor 470: (9-0.2-2)/470', (9 - 0.2 - 2) / 470 * 1e3, 'mA')

# ------------------------------------------------------------------ numbers added while filling the card
sec('Added while filling the card')
show('n-switch heat 0.2 V x 64.44 mA (mW)', 0.2 * 64.4444, 'mW')
show('regulator pass heat (12-6)*0.6', (12 - 6) * 0.6, 'W'); show('load power 6*0.6', 6 * 0.6, 'W')
show('NAND3 total width (x W) = 3*3 + 3*2', 3 * 3 + 3 * 2); show('NOR3 total width = 3*1 + 3*6', 3 * 1 + 3 * 6)
show('amp 1: VC', 15 - 0.00221146 * 2700, 'V'); show('amp 1: VCE', 15 - 0.00221146 * 2700 - 1.50379, 'V'); show('1 mV in -> mV out', 232.558)
show('Darlington: 46 uA controls 0.66 A', 0.66 / 4.58333e-5)
show('AvdB 598.6', 20 * math.log10(598.579)); show('AcmdB 0.03', 20 * math.log10(0.03))
show('coupling at XC = R', 1 / math.sqrt(2)); show('at XC = 0.1R', 1 / math.sqrt(1.01))
show('5 V -> 3.3 V dynamic power', (3.3 / 5) ** 2)
show('color code: brown black yellow', 10 * 10 ** 4); show('yellow violet brown', 47 * 10 ** 1); show('yellow violet gold', 47 * 0.1)
# BJT Amplifier Lab, Table 2 (student's measurements): where is the gain 3 dB under midband (20.2 dB)?
tab = [(10, .230, .872), (30, .230, 1.32), (100, .230, 2.01), (300, .230, 2.27), (1e3, .247, 2.32), (10e3, .230, 2.24), (30e3, .230, 2.37),
       (100e3, .230, 2.34), (300e3, .230, 2.34), (1e6, .247, 2.19), (2e6, .249, 1.91), (5e6, .234, 1.24), (10e6, .232, .728)]
dbs = [(f, 20 * math.log10(vo / vi)) for f, vi, vo in tab]
for f, d in dbs: print('   %8g Hz  %.2f dB' % (f, d))
target = 20.2 - 3
lo = [(dbs[i][0], dbs[i + 1][0]) for i in range(len(dbs) - 1) if dbs[i][1] < target <= dbs[i + 1][1]]
hi = [(dbs[i][0], dbs[i + 1][0]) for i in range(len(dbs) - 1) if dbs[i][1] >= target > dbs[i + 1][1]]
print('   17.2 dB crossed going up between', lo, 'and coming down between', hi)
assert lo == [(30, 100)] and hi == [(2e6, 5e6)]
mid = [d for f, d in dbs if 300 <= f <= 300e3]; show('midband min dB', min(mid)); show('midband max dB', max(mid))
show('Switched 12 V: 3.3 V gate -> VSG', 12 - 3.3); show('Va/VSG on', 12 - 12 * 5.1 / 56.1)
show('project: 5.888/44 mA', 5.888 / 44 * 1e3); show('0.25/12 mA', 0.25 / 12 * 1e3)
show('P8: IC at 4.50 V (mA)', 4.5 / 1.91); show('beta*IB (mA)', 60 * 0.04)

# ------------------------------------------------------------------ numbers added with the second readers' fixes (back half)
sec('Second readers: back half')
show('RDS estimate n = 1/(bn*3)', 1 / ((1 / 9.0) * 3), 'ohm'); show('RDS estimate p = 1/(bp*3)', 1 / ((4 / 75.0) * 3), 'ohm')
show('estimate low by (n) %', (1 - 3.0 / 3.10345) * 100); show('estimate low by (slide 18) %', (1 - 10.0 / 10.5263) * 100)
show('exact R n = 0.2/0.064444', 0.2 / 0.0644444, 'ohm'); show('exact R p = 0.2/0.030933', 0.2 / 0.0309333, 'ohm')
r5 = 0.66 / (2 / 13.64); show('R5 target', r5, 'ohm'); show('distance to 4.7', 4.7 - r5); show('distance to 4.3', r5 - 4.3); show('difference of the two', (r5 - 4.3) - (4.7 - r5))
std = [v for v in e24_all(1e3, 1e6)]
ok = [v for v in std if 17.8e3 <= v <= 88e3]; show('Rbias2: smallest standard in window', min(ok)); show('largest', max(ok))
assert min(ok) == 18e3 and max(ok) == 82e3
show('91k at 12 V -> uA (too little)', (12 - 0.7 - 2.5) / 91e3 * 1e6); show('I at 21 V without the diode drop, 39k (uA)', (21 - 2.5) / 39e3 * 1e6)
show('percent error 139.09 vs 140.43', 100 * (139.091 - 140.426) / 140.426)
show('shorted: 19.64*0.140426', 19.64 * 0.140426, 'W')
show('NOR3 p with ratio 3', 3 * 3); show('NAND k=3: n', 3); show('NOR k=3 p (ratio 2)', 3 * 2)
show('Va measured in limit (V)', 6.4)

# ------------------------------------------------------------------ numbers added with the second readers' fixes (front half)
sec('Second readers: front half')
show('alpha for beta = 50', 50 / 51.0); show('alpha for beta = 400', 400 / 401.0); show('alpha 0.99 -> beta', 0.99 / (1 - 0.99))
ib = (3.0 - 0.7) / 51e3
show('P3: beta*IB (mA)', 53 * ib * 1e3); show('(5-0.3)/2k (mA)', (5 - 0.3) / 2e3 * 1e3); assert 53 * ib >= (5 - 0.3) / 2e3
show('P3 with VCC/R2 (mA) would look active', 5 / 2e3 * 1e3)
show('P8 pinned at 0.3 V', 4.7 - 0.3, 'V'); show('P8 pinned at 0.2 V', 4.7 - 0.2, 'V'); show('P6 VEC', 4.7 - 110 * (4.7 - 0.7) / 100e3 * 1e3, 'V')
VB = 15 * 620 / 4220.0; IE = (VB - 0.7) / 680; rpe = 0.025 / IE
show('amp 1 VB (5 digits)', VB); show('IE mA', IE * 1e3); show("r'e", rpe); show('Av', -par(2700, 1e5) / rpe); show('VC', 15 - IE * 2700); show('VCE', 15 - IE * 2700 - (VB - 0.7))
show('no C3', -par(2700, 1e5) / (rpe + 680)); show('RL removed: IE*RC/25mV', IE * 2700 / 0.025); show('IE*RC (V)', IE * 2700)
show('diff amp with the WHOLE tail (wrong): rpe', 0.025 / 1.60833e-3); show('Av wrong', 10e3 / (2 * 0.025 / 1.60833e-3)); show('dB wrong', 20 * math.log10(10e3 / (2 * 0.025 / 1.60833e-3)))
# cascade first stage (to check "the gain falls to about -6"): 10 V, 4.7k/1k divider, RE1 = 1k bypassed, RC = 3.9k
VB1 = 10 * 1e3 / 5.7e3; IE1 = (VB1 - 0.7) / 1e3; r1 = 0.025 / IE1
show('cascade stage 1: VB', VB1); show('IE1 mA', IE1 * 1e3); show("r'e1", r1); show('VC1 = 10 - IE1*3.9k', 10 - IE1 * 3900)
show('stage 1 unloaded gain', -3900 / r1); show('stage 1 with 150 ohm hung on it', -par(3900, 150) / r1)
show('follower Zin(base) with beta 110', 110 * (12.5 + 317.647))
show('Zin: smallest branch', 560); show('R1||R2', par(3300, 560))

# ------------------------------------------------------------------ added 2026-12-14 after checking the card against a practice quiz
sec('Pot in a regulator divider (section 5 star)')
# Card: "Pot in the divider: lowest Vout with all of it in R_bot, highest with all in R_top."
# Generic numbers (not the quiz's): Vref 2.5 V, fixed R_top 10k, fixed R_bot 10k, a 1k pot between them, wiper on the - input.
Vref, Rt, Rb, P = 2.5, 10e3, 10e3, 1e3
splits = [P * k / 100 for k in range(101)]                       # the part of the pot on the ground side of the wiper
vouts = [Vref * (1 + (Rt + P - x) / (Rb + x)) for x in splits]
show('all of the pot in R_bot', vouts[-1], 'V'); show('all of the pot in R_top', vouts[0], 'V')
CHK('lowest Vout is the all-in-R_bot end', min(vouts) - vouts[-1], 0, 0)
CHK('highest Vout is the all-in-R_top end', max(vouts) - vouts[0], 0, 0)
CHK('Vout falls steadily as the wiper moves toward V_out', sum(1 for i in range(100) if vouts[i + 1] < vouts[i]), 100, 100)

print('\n%d checks failed: %s' % (len(FAIL), FAIL) if FAIL else '\nALL CHECKS PASS')
sys.exit(1 if FAIL else 0)
