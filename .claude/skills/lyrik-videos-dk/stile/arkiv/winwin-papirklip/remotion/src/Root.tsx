import { Composition } from "remotion";
import { Winwin, DURATION, FPS } from "./Winwin";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Winwin" component={Winwin} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
