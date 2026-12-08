import { Composition } from "remotion";
import { KnoklerVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Knokler" component={KnoklerVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
