from wide import *
k=S(1280,720); k.F=700; k.t=1.2; k.D=2
bg(k,1.2,'merah',0); k.poly([(0,650),(640,630),(1280,655),(1280,720),(0,720)],INK,.4)
stk9(k,lambda s:body(s,'mak',800,1130,1.2,mood='worry',look=(1,-.3)),1,800,1130); stk9(k,lambda s:body(s,'zul',1080,1120,1.45,mood='shock',look=(-.4,0),**AR['up']),1,1080,1120)
strip(k,345,140,'7 PERKARA',150,1,G,INK,-.035); strip(k,350,335,'YANG RAMAI',122,1,WH,INK,.015); strip(k,345,535,'TAK SEDAR!',146,1,INK,G,-.025)
k.save('thumb_7.jpg')
