import { Composition } from "remotion";
import { Lab } from "./Lab";
import { LarryVideo, DURATION } from "./Video";
import { LarryVideo2, DURATION2 } from "./Video2";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Larry" component={LarryVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="LarryV2" component={LarryVideo2} durationInFrames={DURATION2} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={3} fps={30} width={1080} height={1920} />
  </>
);
