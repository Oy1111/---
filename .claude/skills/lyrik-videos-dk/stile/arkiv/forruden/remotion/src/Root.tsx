import { Composition } from "remotion";
import { S1BinLadenForruden, DURATION, FPS } from "./S1BinLadenForruden";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="S1BinLadenForruden" component={S1BinLadenForruden} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
