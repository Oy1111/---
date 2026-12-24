import { Composition } from "remotion";
import { RapperFoto, DURATION, FPS } from "./RapperFoto";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="RapperFoto" component={RapperFoto} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
