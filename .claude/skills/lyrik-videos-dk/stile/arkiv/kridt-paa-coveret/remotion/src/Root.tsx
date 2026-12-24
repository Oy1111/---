import { Composition } from "remotion";
import { Begyndelsen, DURATION, FPS } from "./Begyndelsen";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Begyndelsen" component={Begyndelsen} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
