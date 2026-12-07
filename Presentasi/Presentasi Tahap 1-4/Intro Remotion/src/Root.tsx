import React from 'react';
import {Composition} from 'remotion';
import {Intro} from './Intro';
import {FPS, W, H, DURASI} from './util';

export const Root: React.FC = () => (
  <Composition id="IntroAI" component={Intro} durationInFrames={DURASI} fps={FPS} width={W} height={H} />
);
