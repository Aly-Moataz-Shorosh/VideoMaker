// node mlstills.mjs <outSheet.jpg> <scale> <frame...> : stills of comp 'mylife' from out/mlbundle in one browser
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer'; import {execFileSync} from 'child_process'; import fs from 'fs';
const [out, scale, ...fr] = process.argv.slice(2); const serveUrl = process.cwd() + '/out/mlbundle'; fs.rmSync('out/mlst', {recursive: true, force: true}); fs.mkdirSync('out/mlst', {recursive: true});
const b = await openBrowser('chrome'); const o = {serveUrl, id: 'mylife', puppeteerInstance: b, timeoutInMilliseconds: 180000, inputProps: {}}; const composition = await selectComposition(o);
let i = 0; for (const f of fr) await renderStill({...o, composition, frame: Number(f), scale: Number(scale), output: `out/mlst/${String(i++).padStart(2, '0')}.png`});
await b.close({silent: true}); if (out !== '-') execFileSync('python', ['-c', `import glob;from PIL import Image
L=[Image.open(p).convert('RGB') for p in sorted(glob.glob('out/mlst/*.png'))];n=min(6,len(L));w,h=L[0].size;r=-(-len(L)//n);S=Image.new('RGB',(n*w+(n-1)*8,r*h+(r-1)*8),'white')
for i,x in enumerate(L):S.paste(x,((i%n)*(w+8),(i//n)*(h+8)))
S.save('${out}',quality=90)`]); process.exit(0);
