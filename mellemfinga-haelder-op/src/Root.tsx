import { Composition } from "remotion";
import { HaelderOp, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="HaelderOp" component={HaelderOp} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
