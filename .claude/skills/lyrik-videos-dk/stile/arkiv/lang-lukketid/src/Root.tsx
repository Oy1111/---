import React from "react";
import { Composition } from "remotion";
import { Lab } from "./Lab";
import { Smaating, DURATION } from "./Video";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Smaating" component={Smaating} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
    <Composition id="Lab" component={Lab} durationInFrames={90} fps={30} width={1080} height={1920} />
  </>
);
