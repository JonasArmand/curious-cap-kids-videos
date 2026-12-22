# Audio + timing for the HyperFrames episode "Day and Night" (uses the repo's Kokoro/music helpers)
import json, numpy as np, soundfile as sf
from build4 import speak4, music, whoosh, ding, pop, place, SR
LINES=[('cap',"Pip, look! The sun is going down. Where does it go every evening?"),
('pip',"It does not go anywhere, Cap! The Earth is spinning."),
('cap',"The Earth is spinning? I do not feel anything!"),
('pip',"That is because it spins slowly. One full turn takes twenty four hours."),
('cap',"Twenty four hours. That is one whole day!"),
('pip',"Right! Let us try it. This torch is the Sun, and this ball is the Earth."),
('cap',"I will put a tiny sticker on the ball. That is us!"),
('pip',"When our sticker faces the light, it is day."),
('cap',"And when the ball turns away, the sticker is in the dark. That is night!"),
('pip',"The sun is still shining. It is just shining on the other side of the world."),
('cap',"So right now, someone far away is eating breakfast!"),
('pip',"Yes! And when the sticker turns back into the light, we get sunrise."),
('cap',"Quiz time! Does the Sun go around us, or does the Earth spin?"),
('pip',"The Earth spins! You got it!"),
('cap',"Three words to learn: rotate, sunrise, and sunset."),
('pip',"Tonight, look up at the moon, and wave to the other side of the world. Bye!")]
VOICES={'cap':('am_michael',1.0,(1,.84,.1)),'pip':('af_heart',1.05,(1,.45,.7))}
LEAD=3.4
voice,starts,ends,cp,TOTAL=speak4(LINES,VOICES,'hf_episodes/day_and_night/voice.wav',lead=LEAD,gap=.7,tail=3.0)
mix=voice.astype(np.float64).copy(); mu=music(int(TOTAL)+1); mus=np.zeros_like(mix); m=min(mix.size,mu.size); mus[:m]=mu[:m]
mus*=np.minimum(1,(TOTAL-np.arange(mix.size)/SR)/2.5).clip(0,1)
vv=np.convolve(np.abs(mix),np.ones(int(.3*SR))/(.3*SR),'same'); duck=1-.6*np.clip(vv/.06,0,1)
mix=mix+.15*mus*duck
bnd=[LEAD-.3]+[(ends[i]+starts[i+1])/2 for i in range(len(LINES)-1)]
#for b in bnd: place(mix,whoosh(.6),max(0,b-.3),.2)
place(mix,ding(),starts[12]+3.6,.25); place(mix,ding(1568),starts[13]+.1,.3); place(mix,pop(),starts[7],.3); place(mix,pop(),starts[8]+1.0,.3)
mix=mix/max(1,np.abs(mix).max()); sf.write('hf_episodes/day_and_night/mix.wav',mix,SR)
json.dump({'lines':LINES,'starts':starts,'ends':ends,'cp':[(a,b,w,h) for a,b,w,h,_ in cp],'total':TOTAL},open('hf_episodes/day_and_night/timing.json','w'))
print('total',round(TOTAL,1),[round(s,1) for s in starts])
