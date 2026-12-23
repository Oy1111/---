// De få ting i FOTO-2.5D, der er ÆGTE 3D (brugerens ønske: "kun masken er lidt 3D, og noget af tanken").
// Renderes i three.js på et gennemsigtigt lærred og lægges ind i collagen som et almindeligt lag (med 2D-skygge fra motoren).
// Genbruger modellerne fra ../aegte-3d (maske.js). Kræver importmap: "three" -> ../aegte-3d/lib/three.module.min.js
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {mkMaske} from '../aegte-3d/maske.js';

export function lav3D({w=760,h=900}={}){
 const cv=document.createElement('canvas');const r=new THREE.WebGLRenderer({canvas:cv,alpha:true,antialias:true,preserveDrawingBuffer:true});
 r.setPixelRatio(1);r.setSize(w,h,false);r.setClearColor(0x000000,0);r.toneMapping=THREE.ACESFilmicToneMapping;r.toneMappingExposure=.9;
 const S=new THREE.Scene();S.environment=new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.35;
 const key=new THREE.SpotLight(0xffe9cf,9,8,.7,.7,1.4);key.position.set(-.9,1.4,1.4);S.add(key,key.target);   // varm lampe oppe til venstre (samme som 2D-lyset)
 const rim=new THREE.DirectionalLight(0x9fb4ff,.8);rim.position.set(1,.3,-1);S.add(rim);S.add(new THREE.HemisphereLight(0x8a8fa0,0x201c18,.35));
 const cam=new THREE.PerspectiveCamera(24,w/h,.01,20);cam.position.set(0,.03,.86);cam.lookAt(0,.03,0);
 const ting={};
 // Masken (neutral, egen udformning): hænger i elastikken fra en nål lige over den (krogen 17 cm over midten, 5 cm bag), drejes let
 const m=mkMaske({hook:[0,.17,-.05],stil:'neutral'});m.pivot.position.set(0,.17,-.05);ting.maske=m;S.add(m.pivot);m.pivot.visible=false;   // vores egen glatte hvide maske (ikke filmmasken)
 return{cv,
  // tegn én ting med en drejning (yaw/pitch i radianer) og returnér lærredet
  maske(yaw=0,pitch=0,roll=0){m.pivot.visible=true;m.pivot.rotation.set(pitch,yaw,roll,'YXZ');r.render(S,cam);m.pivot.visible=false;return cv}}}
