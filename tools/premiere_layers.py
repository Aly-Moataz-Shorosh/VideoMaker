"""Add motion + sound layers to a COPY of a Premiere 2020 project (.prproj, Project Version 38). The source is only read; an existing target is refused.

build(src, dst, sequence_name, layers) -> new video tracks on top + new sound tracks at the bottom, picture and sound of a layer linked.
layer = {"track": 0 = first new track, 1 = above it (default 0), "at": start in 60 fps frames, "video": full Windows path, "v": {"w","h","tpf": 254016000000/fps, "frames","tcf": 104 for 30 fps},
         "sound": 48 kHz stereo 24-bit wav (optional), "a": {"rate": 48000, "samples": n}}
or {"track", "at", "adjust": {"cube": full Windows path of a 3D LUT, "frames", "label"}} = adjustment layer with Lumetri Color (all settings neutral + this look); it colours only the tracks under it.
or {"track", "at", "still": full Windows path of a .png (transparent works), "v": {"w","h"}, "frames"} = one picture held for any length (structure copied from a still in his own Premiere 2020 file).
Opened in Premiere 2020 on 2026-12-27 (ep1 trial): PNG .mov and ProRes 4444 .mov (ffmpeg) are transparent; ffmpeg's Animation (qtrle) .mov = black + "Error retrieving frame" on every non-key frame. Recipe: docs/47.
or {"track", "at", "sound", "a"} = a sound alone (voices, music) on its own new audio track.
Clips on one new track must not overlap in time. Open the result by double-click / Invoke-Item; Start-Process with the exe said "path does not exist"."""
import sys,re,gzip,os,uuid,json,copy; sys.stdout.reconfigure(encoding="utf-8")
T=254016000000; F60=T//60; Z="00000000-0000-0000-0000-000000000000"
MV="228cda18-3625-4d2d-951e-348879e4ed93"; MA="80b8e3d5-6dca-4195-aefb-cb5f407ab009"
STILL={"tpf":8475667200,"tcf":103,"still":True}; HOUR=107892*8475667200      # a still = 29.97 fps, 12 hours long, used from its first hour on
STE='[{"channellabel":100},{"channellabel":101}]'
from xml.sax.saxutils import escape as esc
def build(src,dst,seqname,layers,into=None,prepare=None):      # into = {track number of a layer: (index of an existing video track or None, index of an existing sound track or None)}: the clips join tracks that are already there (his own saved file, second round). prepare = a function that changes the project text first
    assert os.path.abspath(src).lower()!=os.path.abspath(dst).lower() and not os.path.exists(dst)
    x=gzip.decompress(open(src,"rb").read()).decode("utf8"); x=prepare(x) if prepare else x; n=[max(map(int,re.findall(r'ObjectID="(\d+)"',x)))]; out=[]
    def nid(): n[0]+=1; return str(n[0])
    u=lambda:str(uuid.uuid4())
    seq=[m for m in re.finditer(r'\n\t<Sequence ObjectUID=.*?\n\t</Sequence>',x,re.S) if f"<Name>{seqname}</Name>" in m[0]]; assert len(seq)==1; sq=seq[0][0]; sq0=sq
    tg=re.findall(r'<Second ObjectRef="(\d+)"/>',re.search(r"<TrackGroups .*?</TrackGroups>",sq,re.S)[0])
    ag0=re.search(r'\n\t<AudioTrackGroup ObjectID="(?:%s)".*?\n\t</AudioTrackGroup>'%"|".join(tg),x,re.S)[0]; vg0=re.search(r'\n\t<VideoTrackGroup ObjectID="(?:%s)".*?\n\t</VideoTrackGroup>'%"|".join(tg),x,re.S)[0]
    obj=lambda i:re.search(r'\n\t<(\w+) Object(?:U)?ID="%s".*?\n\t</\1>'%i,x,re.S)[0]
    vt=re.findall(r'ObjectURef="(.*?)"',vg0); at=re.findall(r'ObjectURef="(.*?)"',ag0)
    pid=[int(re.search(r"<NextID>(\d+)</NextID>",x)[1])]; bin_items=[]; vitems=[]; aitems=[]; links=[]
    rel=lambda p:".\\"+os.path.relpath(p,os.path.dirname(dst)) if not os.path.relpath(p,os.path.dirname(dst)).startswith("..") else os.path.relpath(p,os.path.dirname(dst))
    here=os.path.dirname(os.path.abspath(src))      # files next to the source keep working from the copy's folder
    x=re.sub(r"<RelativePath>\.\\(.*?)</RelativePath>",lambda m:"<RelativePath>"+rel(os.path.join(here,m[1]))+"</RelativePath>",x)
    assert all("<TrackItem " not in re.search(r"<TransitionItems.*?</TransitionItems>",obj(i),re.S)[0] for i in (vt[-1],at[-1])),"transitions on the last track"
    def media(path,video,audio):
        name=esc(os.path.basename(path)); mu,mc,pi=u(),u(),u(); mk=nid(); clip={}
        still=bool(video and video.get("still")); dur=43200*T if still else video["frames"]*video["tpf"] if video else audio["samples"]*(T//audio["rate"]); tpf=video["tpf"] if video else T//audio["rate"]
        st=nid(); tag="VideoStream" if video else "AudioStream"
        out.append(f'<Media ObjectUID="{mu}" ClassID="7a5c103e-f3ac-4391-b6b4-7cc3d2f9a7ff" Version="27"><{tag} ObjectRef="{st}"/><RelativePath>{esc(rel(path))}</RelativePath><FilePath>{esc(path)}</FilePath>{"<Infinite>true</Infinite>" if still else ""}<ImplementationID>1fa18bfa-255c-44b1-ad73-56bcd99fceaf</ImplementationID><Title>{name}</Title><FileKey>{u()}</FileKey><ActualMediaFilePath>{esc(path)}</ActualMediaFilePath><ContentAndMetadataState>{Z}</ContentAndMetadataState><ConformedAudioRate>{"9223372036854775807" if video else T//audio["rate"]}</ConformedAudioRate></Media>')
        if video: out.append(f'<VideoStream ObjectID="{st}" ClassID="a36e4719-3ec6-4a0c-ab11-8b4aab377aa5" Version="19">{"<IsStill>true</IsStill>" if still else ""}<SelectedColorSpace>{{}}</SelectedColorSpace><OverriddenColorSpace>{{}}</OverriddenColorSpace><InputLUTSpecified>false</InputLUTSpecified><InputLUTID>{Z}</InputLUTID><FrameRate>{tpf}</FrameRate><FrameRect>0,0,{video["w"]},{video["h"]}</FrameRect><Duration>{dur}</Duration>{"<CodecType>1380013856</CodecType><FieldTypeIsUncertain>true</FieldTypeIsUncertain><OriginalImageOrientationType>1</OriginalImageOrientationType>" if still else "<AlphaType>1</AlphaType>"}</VideoStream>')
        else: out.append(f'<AudioStream ObjectID="{st}" ClassID="0b5cf52f-2b85-4863-890b-8844b64ecfe9" Version="7"><FrameRate>{tpf}</FrameRate><SampleType>4</SampleType><Duration>{dur}</Duration><AudioChannelLayout>{STE}</AudioChannelLayout></AudioStream>')
        sid=nid(); cls=("VideoMediaSource","e64ddf74-8fac-4682-8aa8-0e0ca2248949") if video else ("AudioMediaSource","f588da05-fc2a-4fbc-9383-74d653b379e3")
        out.append(f'<{cls[0]} ObjectID="{sid}" ClassID="{cls[1]}" Version="2"><MediaSource Version="4"><Content Version="10"></Content><Media ObjectURef="{mu}"/></MediaSource><OriginalDuration>{dur}</OriginalDuration></{cls[0]}>')
        out.append(f'<Markers ObjectID="{mk}" ClassID="bee50706-b524-416c-9f03-b596ce5f6866" Version="4"><ByGUID>byGUID</ByGUID><LastMetadataState>{Z}</LastMetadataState><LastContentState>{Z}</LastContentState></Markers>')
        def mkclip(inout,use):
            c=nid(); io="" if inout is None else f"<InPoint>{inout[0]}</InPoint><OutPoint>{inout[1]}</OutPoint>"
            body=f'<Clip Version="18"><MarkerOwner Version="1"><Markers ObjectRef="{mk}"/></MarkerOwner><Source ObjectRef="{sid}"/><ClipID>{u()}</ClipID>{io}{"" if use else "<InUse>false</InUse>"}</Clip>'
            if video: out.append(f'<VideoClip ObjectID="{c}" ClassID="9308dbef-2440-4acb-9ab2-953b9a4e82ec" Version="11">{body}</VideoClip>')
            else:
                sc=[nid(),nid()]; [out.append(f'<SecondaryContent ObjectID="{s}" ClassID="f9d004b5-cb04-4e2f-af6f-64fadc2c4be9" Version="1"><Content ObjectRef="{sid}"/><ChannelIndex>{i}</ChannelIndex></SecondaryContent>') for i,s in enumerate(sc)]
                out.append(f'<AudioClip ObjectID="{c}" ClassID="b8830d03-de02-41ee-84ec-fe566dc70cd9" Version="8">{body}<SecondaryContents Version="1"><SecondaryContentItem Index="0" ObjectRef="{sc[0]}"/><SecondaryContentItem Index="1" ObjectRef="{sc[1]}"/></SecondaryContents><AudioChannelLayout>{STE}</AudioChannelLayout></AudioClip>')
            return c
        def achain():
            c=nid(); out.append(f'<AudioComponentChain ObjectID="{c}" ClassID="3cb131d1-d3c0-47ae-a19a-bdf75ea11674" Version="3"><ComponentChain Version="3"></ComponentChain><DefaultVol>true</DefaultVol><DefaultVolumeComponentID>1</DefaultVolumeComponentID><DefaultChannelVolumeComponentID>2</DefaultChannelVolumeComponentID><ChannelType>1</ChannelType><FrameRate>5292000</FrameRate><AutomationMode>1</AutomationMode><AudioChannelLayout>{STE}</AudioChannelLayout></AudioComponentChain>'); return c
        log,grp=nid(),nid(); mcl=mkclip(None,False); ac="" if video else f'<AudioComponentChains Version="1"><AudioComponentChain Index="0" ObjectRef="{achain()}"/></AudioComponentChains>'
        out.append(f'<ClipLoggingInfo ObjectID="{log}" ClassID="77ab7fdd-dcdf-465d-9906-7a330ca1e738" Version="8"><CaptureMode>{2 if video else 1}</CaptureMode><ClipName>{name}</ClipName><MediaInPoint>0</MediaInPoint><MediaOutPoint>{dur}</MediaOutPoint><MediaFrameRate>{tpf}</MediaFrameRate><TimecodeFormat>{video["tcf"] if video else 200}</TimecodeFormat></ClipLoggingInfo>')
        if video: out.append(f'<ClipChannelGroupVectorSerializer ObjectID="{grp}" ClassID="a3127a8c-95d4-456e-a7f5-171b3f922426" Version="1"></ClipChannelGroupVectorSerializer>')
        else:
            v,a,b=nid(),nid(),nid(); out.append(f'<ClipChannelGroupVectorSerializer ObjectID="{grp}" ClassID="a3127a8c-95d4-456e-a7f5-171b3f922426" Version="1"><ClipChannelVectors Version="1"><ClipChannelVectorItem Index="0" ObjectRef="{v}"/></ClipChannelVectors></ClipChannelGroupVectorSerializer>')
            out.append(f'<ClipChannelVectorSerializer ObjectID="{v}" ClassID="333d203b-3a53-4195-8894-fc7523ff3dc7" Version="1"><ClipChannels Version="1"><ClipChannelItem Index="0" ObjectRef="{a}"/><ClipChannelItem Index="1" ObjectRef="{b}"/></ClipChannels><ChannelType>1</ChannelType></ClipChannelVectorSerializer>')
            [out.append(f'<ClipChannelSerializer ObjectID="{q}" ClassID="5c89aa7a-89a6-4483-becd-f2b1def42316" Version="1"><SourceClipIndex>0</SourceClipIndex><mSourceChannelIndex>{i}</mSourceChannelIndex></ClipChannelSerializer>') for i,q in enumerate((a,b))]
        dm="" if video else "<DefMappingID>0551e2a0-6da1-4691-800e-b3ded5ca94f7</DefMappingID>"
        out.append(f'<MasterClip ObjectUID="{mc}" ClassID="fb11c33a-b0a9-4465-aa94-b6d5db2628cf" Version="11"><LoggingInfo ObjectRef="{log}"/>{ac}<Clips Version="1"><Clip Index="0" ObjectRef="{mcl}"/></Clips><AudioClipChannelGroups ObjectRef="{grp}"/><Name>{name}</Name>{dm}<OriginatingProjectGuid>{Z}</OriginatingProjectGuid><OriginatingMasterClipID>{Z}</OriginatingMasterClipID><MasterClipChangeVersion>1</MasterClipChangeVersion></MasterClip>')
        out.append(f'<ClipProjectItem ObjectUID="{pi}" ClassID="cb4e0ed7-aca1-4171-8525-e3658dec06dd" Version="1"><ProjectItem Version="1"><Node Version="1"><Properties Version="1"><project.icon.view.grid.order>{len(bin_items)+2}</project.icon.view.grid.order></Properties><ID>{pid[0]}</ID></Node><Name>{name}</Name></ProjectItem><MasterClip ObjectURef="{mc}"/></ClipProjectItem>'); pid[0]+=1; bin_items.append(pi)
        def place(start,end):   # ticks on the timeline
            it,ch,sb=nid(),nid(),nid(); h=HOUR if still else 0; c=mkclip((h,h+end-start),True)
            out.append(f'<SubClip ObjectID="{sb}" ClassID="e0c58dc9-dbdd-4166-aef7-5db7e3f22e84" Version="5"><Clip ObjectRef="{c}"/><MasterClip ObjectURef="{mc}"/><Name>{name}</Name><OrigChGrp>0</OrigChGrp></SubClip>')
            if video: out.append(f'<VideoComponentChain ObjectID="{ch}" ClassID="0970e08a-f58f-4108-b29a-1a717b8e12e2" Version="3"><ComponentChain Version="3"></ComponentChain><DefaultMotion>true</DefaultMotion><DefaultMotionComponentID>1</DefaultMotionComponentID><DefaultOpacity>true</DefaultOpacity><DefaultOpacityComponentID>2</DefaultOpacityComponentID></VideoComponentChain>')
            else: ch=achain()
            core=f'<ClipTrackItem Version="8"><ComponentOwner Version="1"><Components ObjectRef="{ch}"/></ComponentOwner><TrackItem Version="3"><Start>{start}</Start><End>{end}</End></TrackItem><SubClip ObjectRef="{sb}"/></ClipTrackItem>'
            out.append(f'<VideoClipTrackItem ObjectID="{it}" ClassID="368b0406-29e3-4923-9fcd-094fbf9a1089" Version="6">{core}<FrameRect>0,0,{video["w"]},{video["h"]}</FrameRect><PixelAspectRatio>1,1</PixelAspectRatio></VideoClipTrackItem>' if video else f'<AudioClipTrackItem ObjectID="{it}" ClassID="064ec682-9ba6-11d5-af2d-9ca32c7d6164" Version="6">{core}<ID>{u()}</ID></AudioClipTrackItem>')
            return it
        return place,dur
    def adjust(start,end,cube,label=None):      # adjustment layer + Lumetri Color with a .cube look, all other settings neutral
        import base64; tp=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"premiere_lumetri_look.json"),encoding="utf8"))
        def b64(raw): return base64.b64encode(raw).decode(),u()[:-8]+"%08x"%(len(raw)+12)
        bl,bh=b64(tp["blob"].replace("@GUID@",str(uuid.uuid1())).replace("@CUBE@",cube).encode("utf8")); nm,nh=b64((os.path.splitext(cube)[0]+"\0").encode("utf-16-le")); cp,cq=b64((cube+"\0").encode("utf-16-le"))      # Premiere wants the full path twice: with and without .cube
        ids=[nid() for _ in tp["params"]]; comp=nid()
        for i,q in zip(ids,tp["params"]): out.append(q.replace("@ID@",i).replace("@BLOB@",bl).replace("@BHASH@",bh).replace("@NAME@",nm).replace("@NHASH@",nh).replace("@CPATH@",cp).replace("@CHASH@",cq).replace("@INDEX@","1"))
        out.append(re.sub(r"@P(\d+)@",lambda m:ids[int(m[1])],tp["component"].replace("@ID@",comp)))
        mu,mc,pi=u(),u(),u(); st,sid,log,grp,mcl,c,sb,ch,it=(nid() for _ in range(9)); D=43200*T; label=esc(label or "Adjustment Layer"); syn='<Node Version="1"><Properties Version="1"><BE.Prefs.SyntheticMedia.DefaultIsDropFrame>false</BE.Prefs.SyntheticMedia.DefaultIsDropFrame></Properties></Node>'
        out.append(f'<Media ObjectUID="{mu}" ClassID="7a5c103e-f3ac-4391-b6b4-7cc3d2f9a7ff" Version="27"><VideoStream ObjectRef="{st}"/><FilePath>1112293707</FilePath><Infinite>true</Infinite><ImplementationID>42008e7a-de6f-4270-96de-7e287abb9b4b</ImplementationID><Title>Black Video</Title><ActualMediaFilePath>1112293707</ActualMediaFilePath><ContentAndMetadataState>{Z}</ContentAndMetadataState><ConformedAudioRate>9223372036854775807</ConformedAudioRate></Media>')
        out.append(f'<VideoStream ObjectID="{st}" ClassID="a36e4719-3ec6-4a0c-ab11-8b4aab377aa5" Version="19"><IsStill>true</IsStill><IsContinuousTime>true</IsContinuousTime><SelectedColorSpace>{{}}</SelectedColorSpace><OverriddenColorSpace>{{}}</OverriddenColorSpace><InputLUTSpecified>false</InputLUTSpecified><InputLUTID>{Z}</InputLUTID><FrameRate>{F60}</FrameRate><FrameRect>0,0,1920,1080</FrameRect><Duration>{D}</Duration><CodecType>1380013856</CodecType><FieldTypeIsUncertain>true</FieldTypeIsUncertain></VideoStream>')
        out.append(f'<VideoMediaSource ObjectID="{sid}" ClassID="e64ddf74-8fac-4682-8aa8-0e0ca2248949" Version="2"><MediaSource Version="4"><Content Version="10"></Content><Media ObjectURef="{mu}"/></MediaSource><OriginalDuration>{D}</OriginalDuration></VideoMediaSource>')
        vc=lambda i,a,b,x1,x2:f'<VideoClip ObjectID="{i}" ClassID="9308dbef-2440-4acb-9ab2-953b9a4e82ec" Version="11"><Clip Version="18">{syn}<Source ObjectRef="{sid}"/><ClipID>{u()}</ClipID><InPoint>{a}</InPoint><OutPoint>{b}</OutPoint>{x1}</Clip>{x2}</VideoClip>'
        out.append(vc(mcl,0,end-start,"<InUse>false</InUse>","")); out.append(vc(c,3600*T,3600*T+end-start,"","<AdjustmentLayer>true</AdjustmentLayer>"))
        out.append(f'<ClipLoggingInfo ObjectID="{log}" ClassID="77ab7fdd-dcdf-465d-9906-7a330ca1e738" Version="8"><CaptureMode>2</CaptureMode><ClipName>{label}</ClipName><MediaFrameRate>{F60}</MediaFrameRate><TimecodeFormat>108</TimecodeFormat></ClipLoggingInfo>')
        out.append(f'<ClipChannelGroupVectorSerializer ObjectID="{grp}" ClassID="a3127a8c-95d4-456e-a7f5-171b3f922426" Version="1"></ClipChannelGroupVectorSerializer>')
        out.append(f'<MasterClip ObjectUID="{mc}" ClassID="fb11c33a-b0a9-4465-aa94-b6d5db2628cf" Version="11"><LoggingInfo ObjectRef="{log}"/><Clips Version="1"><Clip Index="0" ObjectRef="{mcl}"/></Clips><AudioClipChannelGroups ObjectRef="{grp}"/><Name>{label}</Name><IsAdjustmentLayer>true</IsAdjustmentLayer><OriginatingProjectGuid>{Z}</OriginatingProjectGuid><OriginatingMasterClipID>{Z}</OriginatingMasterClipID><MasterClipChangeVersion>4</MasterClipChangeVersion></MasterClip>')
        out.append(f'<ClipProjectItem ObjectUID="{pi}" ClassID="cb4e0ed7-aca1-4171-8525-e3658dec06dd" Version="1"><ProjectItem Version="1"><Node Version="1"><Properties Version="1"><project.icon.view.grid.order>{len(bin_items)+2}</project.icon.view.grid.order></Properties><ID>{pid[0]}</ID></Node><Name>{label}</Name></ProjectItem><MasterClip ObjectURef="{mc}"/></ClipProjectItem>'); pid[0]+=1; bin_items.append(pi)
        out.append(f'<SubClip ObjectID="{sb}" ClassID="e0c58dc9-dbdd-4166-aef7-5db7e3f22e84" Version="5"><Clip ObjectRef="{c}"/><MasterClip ObjectURef="{mc}"/><Name>{label}</Name><OrigChGrp>0</OrigChGrp></SubClip>')
        out.append(f'<VideoComponentChain ObjectID="{ch}" ClassID="0970e08a-f58f-4108-b29a-1a717b8e12e2" Version="3"><ComponentChain Version="3"><Components Version="1"><Component Index="0" ObjectRef="{comp}"/></Components></ComponentChain><DefaultMotion>true</DefaultMotion><DefaultMotionComponentID>1</DefaultMotionComponentID><DefaultOpacity>true</DefaultOpacity><DefaultOpacityComponentID>2</DefaultOpacityComponentID></VideoComponentChain>')
        out.append(f'<VideoClipTrackItem ObjectID="{it}" ClassID="368b0406-29e3-4923-9fcd-094fbf9a1089" Version="6"><ClipTrackItem Version="8"><ComponentOwner Version="1"><Components ObjectRef="{ch}"/></ComponentOwner><TrackItem Version="3"><Start>{start}</Start><End>{end}</End></TrackItem><SubClip ObjectRef="{sb}"/></ClipTrackItem><FrameRect>0,0,1920,1080</FrameRect><PixelAspectRatio>1,1</PixelAspectRatio></VideoClipTrackItem>'); return it
    cache={}
    def get(p,v,a):
        if p not in cache: cache[p]=media(p,v,a)
        return cache[p]
    st={}; vt_new,at_new={},{}                              # track number (0 = first new track) -> clips on it
    for L in sorted(layers,key=lambda q:q["at"]):
        k=L.get("track",0); s=L["at"]*F60
        if not ("video" in L or "still" in L or "adjust" in L):      # sound alone (voices, music): its own audio track, nothing linked
            pa,da=get(L["sound"],None,L["a"]); e=s+da//F60*F60; aq=at_new.setdefault(k,[]); assert not aq or s>=aq[-1][1],"sounds overlap on new track %d"%k; st[r_:=pa(s,e)]=s; aq.append((r_,e)); continue
        vq=vt_new.setdefault(k,[])
        if "adjust" in L: A=L["adjust"]; pl=lambda s,e:adjust(s,e,A["cube"],A.get("label")); e=s+A["frames"]*F60
        elif "still" in L: pl,d=get(L["still"],{**L["v"],**STILL},None); e=s+L["frames"]*F60
        else: pl,d=get(L["video"],L["v"],None); e=s+d//F60*F60
        assert not vq or s>=vq[-1][1],"layers overlap on new track %d"%k
        vi=pl(s,e); vq.append((vi,e)); st[vi]=s
        if L.get("sound"):
            pa,da=get(L["sound"],None,L["a"]); e=s+da//F60*F60; aq=at_new.setdefault(k,[]); assert not aq or s>=aq[-1][1],"sounds overlap on new track %d"%k
            ai=pa(s,e); aq.append((ai,e)); st[ai]=s; links.append((vi,ai))
    items=lambda q:'<TrackItems Version="1">'+"".join(f'<TrackItem Index="{i}" ObjectRef="{r}"/>' for i,r in enumerate(q))+"</TrackItems>"
    def newtrack(old,group,q,uid,idx):
        t=re.sub(r'ObjectUID="[^"]*"',f'ObjectUID="{uid}"',old,1); tid=re.search(r"<NextTrackID>(\d+)<",group)[1]
        t=re.sub(r"<TrackItems Version=\"1\">.*?</TrackItems>",items(q),t,1,re.S); t=re.sub(r"<Index>\d+</Index>",f"<Index>{idx}</Index>",t); t=re.sub(r"(</MediaType>\s*<Index>\d+</Index>\s*)<ID>\d+</ID>",rf"\g<1><ID>{tid}</ID>",t,1)
        t=re.sub(r"<MZ.SourceTrackNumber>-?\d+<","<MZ.SourceTrackNumber>-1<",t); t=re.sub(r"<MZ.SourceTrackState>\d+<","<MZ.SourceTrackState>0<",t)
        g=group.replace("</Tracks>",f'<Track Index="{idx}" ObjectURef="{uid}"/></Tracks>').replace(f"<NextTrackID>{tid}<",f"<NextTrackID>{int(tid)+1}<"); return t,g
    def clone(i,seen):          # deep copy of the track's own fader / meter / panner
        if i in seen: return seen[i]
        o=obj(i); seen[i]=nid(); me=seen[i]; o=re.sub(r'ObjectID="\d+"',f'ObjectID="{me}"',o,1); o=re.sub(r'ObjectRef="(\d+)"',lambda m:f'ObjectRef="{clone(m[1],seen)}"',o); out.append(o); return me
    vg,ag=vg0,ag0; mt=obj(re.search(r'<MasterTrack ObjectRef="(\d+)"',ag0)[1]); inl0=obj(re.search(r'<Inlet ObjectRef="(\d+)"',mt)[1]); inl=inl0
    swap=[]
    def join(track,q):      # put the clips between the ones already on this track, in time order, nothing may overlap
        old=[]
        for r in re.findall(r'<TrackItem Index="\d+" ObjectRef="(\d+)"/>',re.search(r'<TrackItems Version="1">.*?</TrackItems>',track,re.S)[0] if '<TrackItems Version="1">' in track else ""):
            o=obj(r); a=re.search(r"<Start>(\d+)</Start>",o); old.append((int(a[1]) if a else 0,int(re.search(r"<End>(\d+)</End>",o)[1]),r))
        A=sorted(old+q); assert all(b[0]>=a[1] for a,b in zip(A,A[1:])),"clips overlap: "+str([(a,b) for a,b in zip(A,A[1:]) if b[0]<a[1]][:3])
        return re.sub(r'<TrackItems Version="1">.*?</TrackItems>|<TrackItems Version="1"/>',lambda m:items([a[2] for a in A]),track,count=1,flags=re.S)
    for kind,tracks,new in ((0,vt,vt_new),(1,at,at_new)):
        for k in list(new):
            if into and k in into and into[k][kind] is not None: t0=obj(tracks[into[k][kind]]); swap.append((t0,join(t0,[(st[r],e,r) for r,e in new.pop(k)])))
    for n_,k in enumerate(sorted(vt_new)):
        nv,vg=newtrack(obj(vt[-1]),vg,[q[0] for q in vt_new[k]],u(),len(vt)+n_); out.append(nv)
    for n_,k in enumerate(sorted(at_new)):
        au=u(); na,ag=newtrack(obj(at[-1]),ag,[q[0] for q in at_new[k]],au,len(at)+n_)
        seen={}; part=na[na.index("<AudioTrack "):]; new=re.sub(r'ObjectRef="(\d+)"',lambda m:f'ObjectRef="{clone(m[1],seen)}"',part); new=re.sub(r"<ID>[0-9a-f-]{36}</ID>",f"<ID>{u()}</ID>",new); out.append(na.replace(part,new))
        inl=inl.replace("</Sources>",f'<Source Index="{len(at)+n_}" ObjectURef="{au}"/></Sources>')
    lk=[]; k=len(re.findall(r'<Link Index=',sq))
    for a,b in links:
        l=nid(); lk.append(l); out.append(f'<Link ObjectID="{l}" ClassID="149d4ea5-a7d4-4b34-9bb7-16d783904bf2" Version="1"><TrackItemGroup Version="1">{items((a,b))}</TrackItemGroup></Link>')
    sq=sq.replace("</Links>","".join(f'<Link Index="{k+i}" ObjectRef="{l}"/>' for i,l in enumerate(lk))+"</Links>",1)
    for kind,q in (("Audio",at_new),("Video",vt_new)): sq=re.sub(r'(PatchingAndTargeting\.%sPatches\w+>\[)(.*?)(\]<)'%kind,lambda m:m[1]+m[2]+',{"mNumber":-1,"mState":0}'*len(q)+m[3],sq)
    for a,b in [(sq0,sq),(ag0,ag),(vg0,vg),(inl0,inl)]+swap: assert x.count(a)==1; x=x.replace(a,b)
    root=re.search(r"\n\t<RootProjectItem .*?\n\t</RootProjectItem>",x,re.S)[0]; c=len(re.findall(r"<Item Index",root)); x=x.replace(root,root.replace("</Items>","".join(f'<Item Index="{c+i}" ObjectURef="{b}"/>' for i,b in enumerate(bin_items))+"</Items>"))
    x=re.sub(r"<NextID>\d+</NextID>",f"<NextID>{pid[0]}</NextID>",x,1); x=x.replace("\n</PremiereData>","\n\t"+"\n\t".join(o.strip() for o in out)+"\n</PremiereData>",1)
    import xml.etree.ElementTree as ET; ET.fromstring(x)
    os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,"xb").write(gzip.compress(x.encode("utf8"))); return len(out)
