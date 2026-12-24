import { Composition } from "remotion";
import { WinwinNeon, DURATION, FPS } from "./WinwinNeon";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="WinwinNeon" component={WinwinNeon} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
