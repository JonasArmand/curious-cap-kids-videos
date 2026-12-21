import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bglib import *
# 1 day hills
i=sky([(0,'2f7fd6'),(.6,'7cc3f2'),(1,'ffeccb')]); i=glow(i,830,560,500)
for x,y,k in((250,720,1.25),(880,960,.8)): i=cloud(i,x,y,k)
i=hill(i,1230,55,1.1,'a9cbd0','c4dcc0'); i=hill(i,1330,55,3.6,'86bd8c','9ccc74',50); i=hill(i,1480,45,5.4,'7cc23a','23661f'); finish(grass(i),'1.jpg')
# 2 space + sun
i=sky([(0,'050818'),(.6,'10153a'),(1,'1d2160')]); i=stars(i,220); i=glow(i,540,520,620,(1,.9,.55)); finish(i,'2.jpg')
# 3 close sky, soft haze, no ground
i=sky([(0,'3f8fe0'),(.5,'8fd0f5'),(1,'e8f6ff')],1920)
for x,y,k in((200,500,.9),(900,760,1.1),(300,1250,1.0),(850,1550,.8)): i=cloud(i,x,y,k,.85)
finish(i,'3.jpg')
# 4 deep blue sky + sun
i=sky([(0,'1f63c4'),(.6,'4aa3ea'),(1,'a6dcf7')],1920); i=glow(i,880,430,430)
i=cloud(i,230,1500,1.2,.9); finish(i,'4.jpg')
# 5 sunny meadow warm
i=sky([(0,'3b8be0'),(.5,'86cbf5'),(1,'fff0cf')]); i=glow(i,250,620,480)
i=cloud(i,780,800,1.1); i=cloud(i,420,1050,.6,.8)
i=hill(i,1250,50,2.0,'9bcf9a','c8e3b0'); i=hill(i,1370,60,4.5,'8ccc4f','4f9a33',30); i=hill(i,1500,40,.5,'7cc23a','23661f'); finish(grass(i,1580),'5.jpg')
