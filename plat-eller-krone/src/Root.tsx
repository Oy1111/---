import { Composition } from "remotion";
import { PEKVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="PEK" component={PEKVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
