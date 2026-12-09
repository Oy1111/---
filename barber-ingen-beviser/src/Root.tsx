import { Composition } from "remotion";
import { BarberVideo, DURATION } from "./Video";
export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Barber" component={BarberVideo} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
  </>
);
