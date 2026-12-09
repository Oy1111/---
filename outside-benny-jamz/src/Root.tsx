import "./fonts";
import { Composition } from "remotion";
import { Lab } from "./Lab";
import { Outside, DURATION } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Outside" component={Outside} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={90} fps={30} width={1080} height={1920} />
  </>
);
