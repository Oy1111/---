import { Composition } from "remotion";
import { DanniVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Danni" component={DanniVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
