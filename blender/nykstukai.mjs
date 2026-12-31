import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import {mergeDocuments,prune,dedup,resample,textureCompress,unpartition,quantize} from '@gltf-transform/functions';import fs from 'fs';
const D='/home/claude/kk/KayKit-Character-Pack-Adventures-1.0/addons/kaykit_character_pack_adventures/Characters/gltf/',io=new NodeIO().registerExtensions(ALL_EXTENSIONS);
const KEEP={Idle:'stovi',Walking_A:'eina',Cheer:'dziaugiasi',Interact:'dirba',Sit_Floor_Idle:'sedi',PickUp:'renka',Running_A:'bega',Use_Item:'geria'};
for(const [src,out,drop,hat,anim] of [['Barbarian','nykstukas',/Axe|Shield|Mug|Cape|Hat/,'r',1],['Rogue','nykstuke',/Knife|Crossbow|Throwable|Cape/,'p',0]]){
 const d=await io.read(D+src+'.glb'),r=d.getRoot(),mg=await io.read(D+'Mage.glb');
 for(const n of r.listNodes()) if(n.getMesh()&&drop.test(n.getName())) n.dispose();
 for(const a of r.listAnimations()){const k=anim&&KEEP[a.getName()];if(!k){for(const c of a.listChannels())c.dispose();for(const s of a.listSamplers())s.dispose();a.dispose();}else a.setName(k);}
 const hn=mg.getRoot().listNodes().find(n=>n.getName()==='Mage_Hat'),T=[hn.getTranslation(),hn.getRotation(),hn.getScale()],pr=hn.getMesh().listPrimitives()[0],b=r.listBuffers()[0];
 const cp=(a)=>d.createAccessor().setType(a.getType()).setArray(a.getArray().slice()).setNormalized(a.getNormalized()).setBuffer(b);
 const tx=d.createTexture('hat').setImage(fs.readFileSync(`/home/claude/b4/gn/hat-${hat}.png`)).setMimeType('image/png'),m=d.createMaterial('hat').setBaseColorTexture(tx).setRoughnessFactor(.8).setMetallicFactor(0);
 const p=d.createPrimitive().setMaterial(m).setIndices(cp(pr.getIndices()));for(const s of ['POSITION','NORMAL','TEXCOORD_0'])p.setAttribute(s,cp(pr.getAttribute(s)));
 const n=d.createNode('Hat').setMesh(d.createMesh('Hat').addPrimitive(p)).setTranslation(T[0]).setRotation(T[1]).setScale(T[2]);r.listNodes().find(x=>x.getName()==='head').addChild(n);
 await d.transform(resample(),prune(),dedup());await io.write(`/home/claude/b4/gn/${out}0.glb`,d);console.log(out,r.listAnimations().map(a=>a.getName()),r.listMeshes().length);
}
