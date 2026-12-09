import React from "react";
import { Composition } from "remotion";
import { Main, DURATION, FPS } from "./Composition";

export const RemotionRoot: React.FC = () => (
  <Composition id="Main" component={Main} durationInFrames={DURATION} fps={FPS} width={1080} height={1920} />
);
