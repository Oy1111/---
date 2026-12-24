import { Composition } from "remotion";
import { Baiana, DURATION, FPS } from "./Baiana";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Baiana" component={Baiana} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
