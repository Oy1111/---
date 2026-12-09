import { Composition } from "remotion";
import { StepperVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Stepper" component={StepperVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
