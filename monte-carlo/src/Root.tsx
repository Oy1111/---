import { Composition } from "remotion";
import { MonteCarlo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <Composition id="MonteCarlo" component={MonteCarlo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
);
