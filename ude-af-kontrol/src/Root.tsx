import { Composition } from "remotion";
import { AltingVideo, DURATION } from "./Video";
import { Cast } from "./Cast";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Kontrol" component={AltingVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Cast" component={Cast} durationInFrames={30} fps={30} width={1080} height={1920} />
  </>
);
