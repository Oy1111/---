import { Composition } from "remotion";
import { Sommer, DURATION, FPS } from "./Sommer";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Sommer" component={Sommer} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
