import React from "react";
import { Composition } from "remotion";
import { Chicagenhagen, DURATION, FPS } from "./Composition";

export const RemotionRoot: React.FC = () => (
  <Composition id="Chicagenhagen" component={Chicagenhagen} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
);
