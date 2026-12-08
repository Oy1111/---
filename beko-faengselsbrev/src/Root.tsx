import { Composition } from "remotion";
import { BekoVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Beko" component={BekoVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
