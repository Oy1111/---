import { Composition } from "remotion";
import { BigSpender, DURATION, FPS } from "./Video";
export const RemotionRoot: React.FC = () => (
  <Composition id="BigSpender" component={BigSpender} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
);
