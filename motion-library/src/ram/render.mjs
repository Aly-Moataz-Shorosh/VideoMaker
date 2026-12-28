// Bundle once, then stills or clips. node src/ram/render.mjs bundle | stills <out.jpg> <scale> comp:frame ... | clip <comp> <out> <opaque|alpha> [from to]
import {bundle} from '@remotion/bundler';
import {renderStill, renderMedia, selectComposition} from '@remotion/renderer';
import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
const [cmd, ...a] = process.argv.slice(2), B = process.env.RB || 'G:/Temp/ram/ram_bundle';
if (cmd === 'bundle') { // the public folder is only LINKED (gigabytes of frames): take the link off first, then the old bundle, never the real files
  const L = path.join(B, 'public'), E = B + '_empty'; if (fs.existsSync(L)) { if (fs.lstatSync(L).isSymbolicLink()) fs.unlinkSync(L); else fs.rmSync(L, {recursive: true, force: true}); } fs.rmSync(B, {recursive: true, force: true}); fs.mkdirSync(E, {recursive: true});
  await bundle({entryPoint: path.resolve('src/ram/index.tsx'), publicDir: E, outDir: B}); fs.rmSync(path.join(B, 'public'), {recursive: true, force: true}); fs.symlinkSync(path.resolve('public_ram'), path.join(B, 'public'), 'junction'); console.log('bundled'); }
if (cmd === 'stills') { const [out, scale, ...fr] = a, tmp = fs.mkdtempSync('G:/Temp/ram/tmp/ramst-'); let i = 0; const comps = {};
  for (const q of fr) { const [id, f] = q.split(':'); comps[id] ??= await selectComposition({serveUrl: B, id}); await renderStill({serveUrl: B, composition: comps[id], frame: +f, output: path.join(tmp, String(i++).padStart(2, '0') + '.png'), scale: +scale}); }
  execFileSync('python', [path.resolve('src/ram/sheet.py'), tmp, out]); fs.rmSync(tmp, {recursive: true}); console.log(out); }
if (cmd === 'clip') { const [id, out, mode, f0, f1] = a, composition = await selectComposition({serveUrl: B, id}); await renderMedia({serveUrl: B, composition, outputLocation: out, muted: true, concurrency: +(process.env.CONC || 4), frameRange: f0 ? [+f0, +f1] : null,
  ...(mode === 'alpha' ? {codec: 'prores', proResProfile: '4444', imageFormat: 'png', pixelFormat: 'yuva444p10le'} : {codec: 'h264', crf: 14, imageFormat: 'jpeg', jpegQuality: 95, pixelFormat: 'yuv420p'})}); console.log(out); }

if (cmd === 'png') { const [dir, ...fr] = a; fs.mkdirSync(dir, {recursive: true}); for (const q of fr) { const [id, f] = q.split(':'); await renderStill({serveUrl: B, composition: await selectComposition({serveUrl: B, id}), frame: +f, output: path.join(dir, `${id}_${f}.png`)}); } console.log(fr.length, 'png'); }
