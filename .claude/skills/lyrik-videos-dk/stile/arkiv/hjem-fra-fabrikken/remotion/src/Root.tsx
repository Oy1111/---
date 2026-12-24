import { Composition } from "remotion";
import { Hjem, DURATION, FPS } from "./Hjem";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Hjem" component={Hjem} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
