import { Composition } from "remotion";
import { NikJay, DURATION, FPS } from "./NikJay";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="NikJay" component={NikJay} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
