import { Composition } from "remotion";
import { NikJayPoolen, DURATION, FPS } from "./NikJayPoolen";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="NikJayPoolen" component={NikJayPoolen} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
