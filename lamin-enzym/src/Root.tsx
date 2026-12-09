import { Composition } from "remotion";
import { EnzymVideo } from "./Video";
import { DURATION_FRAMES } from "./data/timing";

export const RemotionRoot: React.FC = () => (
  <Composition id="Enzym" component={EnzymVideo} durationInFrames={DURATION_FRAMES} fps={30} width={1080} height={1920} />
);
