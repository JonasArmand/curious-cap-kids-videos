from snd import *   # TEMPLATE: replace the cues. Every sound has a cause on screen and lands on its frame. Vary them.
P(pop(),W('PANCAKE',1),.4); P(slide(.35,300,620),W('BIGGER',1)-.05,.5); P(click(),W('SCHOOL',2),.5)
hush(W('NOW',2)-.1,W('LEO',2),.15); P(boom(),W('LEO',2),.8); steps(W('HAS',2),W('HAS',2)+.6,.15,.4)
done(); print('ok')
