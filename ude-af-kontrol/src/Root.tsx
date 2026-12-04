import { Composition } from "remotion";
import { AltingVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Kontrol" component={AltingVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
