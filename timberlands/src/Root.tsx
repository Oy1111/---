import "./fonts";
import { Composition } from "remotion";
import { Lab } from "./Lab";
import { TimberlandsVideo, DURATION } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Timberlands" component={TimberlandsVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={30} fps={30} width={1080} height={1920} defaultProps={{ v: "boot", t: 0 }} />
  </>
);
