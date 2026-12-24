import { Composition } from "remotion";
import { OfflineVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Offline" component={OfflineVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
