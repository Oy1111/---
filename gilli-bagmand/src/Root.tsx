import {Composition} from 'remotion';
import {Video} from './Video';
import {TOTAL} from './data/timing';

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="Bagmand" component={Video} durationInFrames={Math.round(TOTAL * 30)} fps={30} width={1080} height={1920} />
  </>
);
