import type {Scene, Move} from '../engine/frame';
import type {TransKind, TransOpt} from '../engine/trans';
import {s01} from './s01';
import {s02} from './s02';
import {s03} from './s03';
import {s04} from './s04';
import {s05} from './s05';
import {s06} from './s06';
import {s07} from './s07';
import {s08} from './s08';
import {s09} from './s09';
import {s10} from './s10';
import {s11} from './s11';
import {s12} from './s12';
import {s13} from './s13';
import {s14} from './s14';
import {s15, s18} from './s15';
import {s16, s19} from './s16';
import {s17} from './s17';
import {s20} from './s20';

// overgang IND i scenen + kamerabevægelse hen over den (aldrig samme overgang to gange i træk)
const PLAN: [Scene, TransKind, Move, TransOpt?][] = [
  [s01, 'cut', 'push'],
  [s02, 'whip', 'rise', {dir: 1}],
  [s03, 'card', 'pull', {dir: 1}],
  [s04, 'zoom', 'panR'],
  [s05, 'stamp', 'push', {stampTxt: 'SORT'}],
  [s06, 'cube', 'panL', {dir: 1}],
  [s07, 'roll', 'push'],
  [s08, 'tilt', 'rise'],
  [s09, 'flip', 'orbit'],
  [s10, 'iris', 'pull', {fx: 540, fy: 1250}],
  [s11, 'card', 'panL', {dir: -1}],
  [s12, 'zoom', 'push'],
  [s13, 'cube', 'drop', {dir: -1}],
  [s14, 'stamp', 'push', {stampTxt: 'NÆGTER'}],
  [s15, 'zoom', 'pull'],
  [s16, 'whip', 'panR', {dir: -1}],
  [s17, 'cube', 'push', {dir: 1}],
  [s18, 'card', 'push', {dir: 1}],
  [s19, 'tilt', 'orbit'],
  [s20, 'flip', 'none'],
];
for (const [sc, tr, mv, o] of PLAN) { sc.trans = tr; sc.move = mv; if (o) sc.topt = o; }
export const SCENES = PLAN.map((p) => p[0]).sort((a, b) => a.start - b.start);
