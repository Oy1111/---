import { Composition } from "remotion";
import { Praesident, DURATION, FPS } from "./Praesident";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Praesident" component={Praesident} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
