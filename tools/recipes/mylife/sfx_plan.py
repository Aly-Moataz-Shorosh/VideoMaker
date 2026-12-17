# every sound sits on the thing you see. tl() = his second, sg() = song second. Soft levels: his voice is the film.
S='assets/suno/'
# opening: the shot opens, messages land, the year ticks
fx('whoosh_1',tl(.82),-17); fx('paper',tl(1.0),-18)
for i,t in enumerate(np.arange(1.25,4.6,.21)): fx(('pop_1','pop_2','pop_3')[i%3],tl(float(t)),-25+(i%4))
for y in range(1,17): fx('tick',tl(1.75+3*y/17),-25)
# planes + lanterns + jar
fx('whoosh_2',tl(5.16),-17); fx(S+'swarm_c6cd.mp3',tl(5.5),-20,fo=.4); fx('swish',tl(5.7),-20); fx('swish',tl(6.3),-22)
for t in (7.54,7.98,8.54,9.10): fx('ding',tl(t),-23); fx('click',tl(t)-.02,-17)
fx(S+'swarm_c6cd.mp3',tl(7.7),-23,fo=.5); fx('whoosh_3',tl(9.3),-18)
# the three of them
fx('whoosh_1',tl(11.8),-18); fx('typing',tl(12.0),-25,0,2.8,.1,.3)
for t in (12.36,12.62,13.3): fx('pop_2',tl(t),-17)
# farewell: one low breath, the tide, sea under the song
fx('wind',tl(97.5),-24,0,3,.8,1.2); fx('swoop_down',sg(-.35),-18)
fx(S+'sea_f5e9.mp3',sg(2.2),-17,0,8.3,.9,.6)
# Youssef
fx('whoosh_2',tl(127.1),-17); fx('pop_1',tl(127.5),-20); fx('pop_3',tl(127.7),-20); fx('click',tl(128.3),-13); fx('ding',tl(128.44),-22)
fx('whoosh_3',tl(128.95),-18); fx(S+'sea_f5e9.mp3',tl(129.2),-25,0,7.4,.6,.8); fx('paper',tl(129.5),-18); fx('paper',tl(129.9),-15); fx('stamp',tl(129.97),-15)
for t in (131.6,132.2,132.8): fx('pop_1',tl(t),-24)
fx('swoop_down',tl(134.95),-19); fx('pour',tl(135.1),-23,0,1.2,.1,.4); fx('pop_2',tl(136.1),-15); fx('ding',tl(136.14),-23)
# the dive
fx('swoop_down',tl(136.5),-16); fx(S+'swarm_c6cd.mp3',tl(137.1),-18,fo=.5); fx('paper',tl(137.1),-21)
for i in range(14): fx('tick',tl(137.3+i*.085),-25)
fx('swoop_down',tl(138.98),-19); fx('tape',tl(139.4),-23,0,1.4,.1,.5)
fx('swoop_down',tl(141.18),-19)
for i in range(8): fx(('pop_1','pop_2','pop_3')[i%3],tl(141.6+i*.16),-22)
