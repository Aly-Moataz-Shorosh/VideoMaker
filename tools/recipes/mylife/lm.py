# face landmarks of Aly (his video) and Youssef (his public Instagram page) -> traced outlines for the drawings
import json, pathlib, sys, numpy as np, mediapipe as mp, cv2
from mediapipe.tasks.python import vision, BaseOptions
from PIL import Image
opt=vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=str(pathlib.Path.home()/'ai-models'/'face_landmarker.task')))
L=vision.FaceLandmarker.create_from_options(opt)
y=Image.open('input/screencapture-instagram-youssef-fathy-ai-2026-12-17-23_12_59.png').convert('RGB')
ims={'aly':Image.open('work/look/aly.png').convert('RGB'),
 'ys1':y.crop((818,440,1100,820)).resize((1128,1520),3),'ys2':y.crop((610,70,780,240)).resize((1020,1020),3)}
G={'oval':[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109],
'browL':[70,63,105,66,107,55,65,52,53,46],'browR':[300,293,334,296,336,285,295,282,283,276],
'eyeL':[33,246,161,160,159,158,157,173,133,155,154,153,145,144,163,7],'eyeR':[362,398,384,385,386,387,388,466,263,249,390,373,374,380,381,382],
'nose':[168,6,197,195,5,4,1,19,94,2],'noseW':[129,98,97,2,326,327,358],'lips':[61,185,40,39,37,0,267,269,270,409,291,375,321,405,314,17,84,181,91,146]}
out={}
for k,im in ims.items():
    r=L.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.asarray(im).copy()))
    if not r.face_landmarks: print(k,'none'); continue
    P=np.array([[p.x*im.width,p.y*im.height] for p in r.face_landmarks[0]])
    c=(P[234]+P[454])/2; w=np.linalg.norm(P[454]-P[234]); ang=np.arctan2(*(P[454]-P[234])[::-1])
    R=np.array([[np.cos(-ang),-np.sin(-ang)],[np.sin(-ang),np.cos(-ang)]])
    Q=((P-c)/w*200)@R.T
    out[k]={g:Q[i].round(1).tolist() for g,i in G.items()}
    print(k,im.size,'face w',round(w),'ang',round(np.degrees(ang),1),'top',Q[10].round(),'chin',Q[152].round(),'eyes',Q[159].round(),Q[386].round(),'mouth',Q[61].round(),Q[291].round(),'nose',Q[1].round(), 'jaw',Q[172].round(),Q[397].round())
    a=np.asarray(im).copy()
    for i in G['oval']: cv2.circle(a,tuple(int(v) for v in P[i]),5,(0,255,0),-1)
    Image.fromarray(a).save(f'work/look/lm_{k}.jpg')
json.dump(out,open('work/faces.json','w'))
