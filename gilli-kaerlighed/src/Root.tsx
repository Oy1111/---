import React from "react";
import { Composition } from "remotion";
import { Video, DURATION } from "./Video";
import { Lab } from "./Lab";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition id="Kaerlighed" component={Video} durationInFrames={DURATION} fps={30} width={1080} height={1920} />
      <Composition id="Lab" component={Lab} durationInFrames={1650} fps={30} width={1080} height={1920} />
    </>
  );
};
