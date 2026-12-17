import { Composition } from "remotion";
import { S1BinLaden, DURATION, FPS } from "./S1BinLaden";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="S1BinLaden" component={S1BinLaden} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
  </>
);
