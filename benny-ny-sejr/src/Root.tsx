import { Composition } from "remotion";
import { Lab } from "./Lab";
import { NySejr, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="NySejr" component={NySejr} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={3} fps={30} width={1080} height={1920} defaultProps={{ d: 0 }} />
  </>
);
