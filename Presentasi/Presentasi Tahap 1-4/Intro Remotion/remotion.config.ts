import {Config} from '@remotion/cli/config';
import {existsSync} from 'fs';

// Peramban untuk merender. Atur REMOTION_BROWSER bila Chrome/Chromium tidak ditemukan otomatis.
const browser = process.env.REMOTION_BROWSER;
if (browser && existsSync(browser)) Config.setBrowserExecutable(browser);
Config.setVideoImageFormat('jpeg');
Config.setJpegQuality(92);
Config.setConcurrency(3);
