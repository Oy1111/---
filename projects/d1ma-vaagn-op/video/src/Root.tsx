import React from "react";
import { Composition } from "remotion";
import { Main, TOTAL } from "./Main";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="VaagnOp" component={Main} durationInFrames={Math.round(TOTAL * 30)} fps={30} width={1080} height={1920} />
  </>
);
