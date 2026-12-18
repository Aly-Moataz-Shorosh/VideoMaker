// node out/thumbstill.mjs <out.jpg> <v> : the reel cover from out/mlbundle
import {renderStill, selectComposition} from '@remotion/renderer';
const [out, v] = process.argv.slice(2); const o = {serveUrl: process.cwd() + '/out/mlbundle', id: v === 'w' ? 'mylife-thumb-w' : 'mylife-thumb', inputProps: {v}, timeoutInMilliseconds: 180000};
const composition = await selectComposition(o); await renderStill({...o, composition, frame: 0, output: out, imageFormat: 'jpeg', jpegQuality: 95}); process.exit(0);
