import { Composition } from "remotion";
import { SugoVideo, SugoWorld, SugoText, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Sugo" component={SugoVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="World" component={SugoWorld} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Text" component={SugoText} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
