import { Composition } from "remotion";
import { GilliVideo, DURATION } from "./Video";
import { Lab } from "./Lab";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Gilli" component={GilliVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={6} fps={30} width={1080} height={1920} />
  </>
);
