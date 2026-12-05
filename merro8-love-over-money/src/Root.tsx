import { Composition } from "remotion";
import { LoveVideo, DURATION } from "./Video";
import { Lab } from "./Lab";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Love" component={LoveVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={1} fps={30} width={1080} height={1920} />
  </>
);
