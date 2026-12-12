// 把页面里每个 .wx-block > * 截成 png（浅色、3 倍图、圆角外透明）
//   node tools/wechat/shoot.mjs <页面 html> <输出目录> <文件名前缀>
// Playwright 用 bct 仓库里装好的 playwright-core 和本机 Chrome；路径不同时用环境变量 PLAYWRIGHT_CORE、CHROME 指定
import { createRequire } from 'node:module';
import { readdirSync } from 'node:fs';
import { join } from 'node:path';
import { pathToFileURL } from 'node:url';

function playwright() {
    if (process.env.PLAYWRIGHT_CORE) return createRequire(join(process.env.PLAYWRIGHT_CORE, 'package.json'))('playwright-core');
    const pnpm = join(process.env.HOME, 'Documents/Git/bct/node_modules/.pnpm');
    const dir = readdirSync(pnpm).filter((d) => d.startsWith('playwright-core@')).sort().pop();
    return createRequire(join(pnpm, dir, 'node_modules/playwright-core/package.json'))('playwright-core');
}

const [page, outDir, prefix] = process.argv.slice(2);
const { chromium } = playwright();
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: ['--force-color-profile=srgb'] });
const tab = await browser.newPage({ viewport: { width: 760, height: 900 }, deviceScaleFactor: 3, colorScheme: 'light' });
await tab.goto(pathToFileURL(page).href);
await tab.waitForLoadState('networkidle');
await tab.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map((i) => i.decode().catch(() => {}))); });
const blocks = tab.locator('.wx-block');
const n = await blocks.count();
for (let i = 0; i < n; i++) {
    await blocks.nth(i).screenshot({ path: join(outDir, `${prefix}-${i + 1}.png`), omitBackground: true });
}
console.log(n);
await browser.close();
