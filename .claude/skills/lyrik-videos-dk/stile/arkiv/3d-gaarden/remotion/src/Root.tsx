import { Composition } from "remotion";
import { Drama, DURATION, FPS } from "./Drama";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Drama" component={Drama} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
