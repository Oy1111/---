import { Composition } from "remotion";
import { WinwinSkaermtid, DURATION, FPS } from "./WinwinSkaermtid";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="WinwinSkaermtid" component={WinwinSkaermtid} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
