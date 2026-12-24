import {AbsoluteFill, Html5Audio, continueRender, delayRender, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {useLayoutEffect, useRef, useState} from 'react';
import {renderFrame} from './engine/frame';
import {post} from './engine/post';
import {SCENES} from './scenes';
import {CLIP} from './data/timing';

const FONTS: [string, string, FontFaceDescriptors?][] = [
  ['Anton', 'Anton.woff2'], ['PlayfairI', 'PlayfairItalic.woff2', {style: 'italic'}], ['P900', 'Playfair900.woff2', {weight: '900'}],
  ['Fraktur', 'Fraktur.woff2'], ['SMono', 'SpaceMonoBold.woff2', {weight: '700'}],
];
let fontsReady: Promise<void> | null = null;
const loadFonts = () => {
  if (!fontsReady) fontsReady = Promise.all(FONTS.map(async ([n, f, d]) => { const ff = new FontFace(n, `url(${staticFile(f)})`, d); await ff.load(); document.fonts.add(ff); })).then(() => undefined);
  return fontsReady;
};

export const Video: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const ref = useRef<HTMLCanvasElement>(null);
  const [ok, setOk] = useState(false);
  const [handle] = useState(() => delayRender('fonts'));
  useLayoutEffect(() => { loadFonts().then(() => { setOk(true); continueRender(handle); }); }, [handle]);
  useLayoutEffect(() => {
    if (!ok || !ref.current) return;
    const ctx = ref.current.getContext('2d')!;
    renderFrame(ctx, SCENES, frame / fps, post);
  }, [frame, fps, ok]);
  return (
    <AbsoluteFill style={{backgroundColor: '#000'}}>
      <canvas ref={ref} width={1080} height={1920} style={{width: '100%', height: '100%'}} />
      <Html5Audio src={staticFile('bagmand.mp3')} trimBefore={Math.round(CLIP * fps)} />
    </AbsoluteFill>
  );
};
