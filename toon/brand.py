"""Channel avatar and banner in the v5 style."""
from toon import *; import day_night as D, toon, leaves as LV
from ep import Cam as C2
def scene(cm,dr,W2,H2,sun=(1420,600)):
    f=plate(D.SKY1,cm,.12); x,y=cm.pt(*sun,.2); f=glow(f,x,y,900,(60,130,255),.6); f=glow(f,x,y,330,(120,205,255),.9); cv2.circle(f,(int(x),int(y)),int(112*cm.m(.2)[0]),(165,238,255),-1,cv2.LINE_AA)
    f=over(f,plate(D.CL,cm,.25,cv2.BORDER_CONSTANT)); f=over(f,plate(D.GD[0],cm,.45)); f=over(f,plate(D.GD[1],cm,.7)); f=over(f,plate(D.GD[2],cm,1.)); c=D.LA.clear(); cm.ctx(c); dr(c); return over(f,D.LA.arr(),rim=((.35,.68,1),-5*cm.z,1))
# avatar: 1080 square crop of a close-up, everything important inside the circle
cm=Cam(960,560,2.15); f=scene(cm,lambda c:(boy(c,925,1010,1.0,.9,((22,8),(22,8)),.8,(.25,-.1),d=1,shadow=0),pip(c,1098,440,.60,.62,.5,(-.7,.3))),0,0,(1180,560)); f=grade(f,0,.2); a=f[:,420:1500]; cv2.imwrite('/tmp/avatar.png',cv2.resize(a,(800,800),interpolation=cv2.INTER_AREA))
m=np.zeros((800,800,3),np.uint8); cv2.circle(m,(400,400),400,(255,255,255),-1,cv2.LINE_AA); cv2.imwrite('/tmp/avatar_round.jpg',cv2.resize(cv2.multiply(cv2.resize(a,(800,800),interpolation=cv2.INTER_AREA),m,scale=1/255),(400,400)))
# banner 2560x1440; safe area = middle 1546x423 -> in 1920x1080 space: x 380..1540, y 381..699
cm=Cam(960,640,1.0)
def dr(c): boy(c,445,905,.50,.9,((22,8),(98,160)),.7,(.5,0),shadow=.35,sh_dx=-40); pip(c,1500,560,.88,.6,.5,(-.8,.2)); LV.leaf(c,330,700,.3,-.5,LV.ORG); LV.leaf(c,1735,760,.32,.6,LV.RED); LV.helper(c,1650,480,.8,1,LV.GRN,1,happy=1)
f=scene(cm,dr,0,0,(1600,560)); f=place_globe(f,globe(20,20,sun=(-.6,.4,.69),city=0),215,300,120,7); f=grade(f,1,.18); c=D.LA.clear(); text(c,'Curious Cap Kids',960,480,92,(1,.84,.12),1,.2); text(c,'Little stories. Big science.',960,585,50,(1,1,1),1,.22); f=over(f,D.LA.arr()); b=cv2.resize(f,(2560,1440),interpolation=cv2.INTER_CUBIC); cv2.imwrite('/tmp/banner.jpg',b,[1,93])
p=cv2.resize(b,(1280,720)); cv2.rectangle(p,(253,254),(1027,466),(255,255,255),1); cv2.imwrite('/tmp/banner_prev.jpg',p)
