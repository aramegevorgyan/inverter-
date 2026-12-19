* Educational CMOS inverter, generic Level-1 MOS models.
* NOT calibrated SAED PDK 32/28 nm; use only for demonstration.
.param SUPPLY=1.05 WP=350n WN=200n CHLEN=30n LOAD=4f
VDD vdd 0 'SUPPLY'
VIN in 0 PULSE(0 'SUPPLY' 250p 100p 100p 900p 2n)
MP out in vdd vdd PM L='CHLEN' W='WP'
MN out in 0 0 NM L='CHLEN' W='WN'
CL out 0 'LOAD'
.model NM NMOS LEVEL=1 VTO=0.35 KP=220u
.model PM PMOS LEVEL=1 VTO=-0.35 KP=110u
.temp 25
.tran 0.25p 4n
.measure tran tPHL TRIG v(in) VAL='SUPPLY/2' RISE=1
+ TARG v(out) VAL='SUPPLY/2' FALL=1
.measure tran tPLH TRIG v(in) VAL='SUPPLY/2' FALL=1
+ TARG v(out) VAL='SUPPLY/2' RISE=1
.measure tran tR TRIG v(out) VAL='SUPPLY*0.1' RISE=1
+ TARG v(out) VAL='SUPPLY*0.9' RISE=1
.measure tran tF TRIG v(out) VAL='SUPPLY*0.9' FALL=1
+ TARG v(out) VAL='SUPPLY*0.1' FALL=1
.print tran v(in) v(out)
.end
