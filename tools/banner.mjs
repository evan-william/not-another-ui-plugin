import { createRequire } from 'node:module'
import { mkdir, readFile } from 'node:fs/promises'
import { join } from 'node:path'

const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright')
const output = process.argv[2] || '.reference-cache/banner-frames'
const agents = [
  ['Claude', 'claude.svg'], ['Codex', 'openai-dark.svg'], ['Gemini', 'gemini.svg'],
  ['Cursor', 'cursor-dark.svg'], ['Grok', 'grok-dark.svg'], ['Windsurf', 'windsurf-dark.svg'],
]
const cards = await Promise.all(agents.map(async ([label, file], index) => {
  const art = await readFile(new URL('../assets/icons/' + file, import.meta.url))
  return `<g class="agent" data-i="${index}" transform="translate(${503 + index % 3 * 150} ${46 + Math.floor(index / 3) * 112})">
    <rect width="135" height="96" rx="13" fill="#161e2a" stroke="#36465b"/>
    <path d="M10 15V10H15 M120 10 H125 V15" fill="none" stroke="#51627b"/>
    <circle cx="67.5" cy="40" r="23" fill="#202b3a"/>
    <image x="53.5" y="26" width="28" height="28" href="data:image/svg+xml;base64,${art.toString('base64')}"/>
    <text x="67.5" y="78" text-anchor="middle" fill="#d3deee" font-size="13">${label}</text>
  </g>`
}))
const scene = `<svg xmlns="http://www.w3.org/2000/svg" width="980" height="300" viewBox="0 0 980 300" font-family="Segoe UI, sans-serif">
  <defs>
    <linearGradient id="ink"><stop stop-color="#101822"/><stop offset="1" stop-color="#192435"/></linearGradient>
    <pattern id="grid" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r="0.8" fill="#7287a9" opacity=".23"/></pattern>
  </defs>
  <rect x=".5" y=".5" width="979" height="299" rx="23" fill="url(#ink)" stroke="#3f5068"/>
  <path fill="url(#grid)" d="M474 18h464a22 22 0 0 1 22 22v220a22 22 0 0 1-22 22H474z"/>
  <path d="M474 31v238" stroke="#35465f"/>
  <path d="M71 60H108 M87 43V77 M80 53L94 67 M94 53L80 67" stroke="#eca780" stroke-width="1.5"/>
  <text x="120" y="64" fill="#e9a681" font-size="13" font-weight="600" letter-spacing="2">THE UI FIELD GUIDE</text>
  <text x="67" y="139" fill="#f5f4ef" font-size="53" letter-spacing="-3.2" font-weight="650">Not Another</text>
  <text x="67" y="195" fill="#f5f4ef" font-size="53" letter-spacing="-3.2" font-weight="650">UI Skill</text>
  <text x="70" y="234" fill="#c3cddd" font-size="15">Design references and engineering playbooks.</text>
  ${cards.join('')}
</svg>`

await mkdir(output, { recursive: true })
const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH, headless: true })
try {
  const page = await browser.newPage({ viewport: { width: 980, height: 300 } })
  await page.setContent('<body style="margin:0;background:#101822">' + scene + '</body>')
  await page.locator('svg').screenshot({ path: 'assets/banner.png' })
  for (let frame = 0; frame < 32; frame++) {
    await page.evaluate(index => {
      for (const card of document.querySelectorAll('.agent')) {
        const local = (index - Number(card.dataset.i) * 3) / 12
        const strength = local > 0 && local < 1 ? Math.sin(Math.PI * local) ** 2 : 0
        card.querySelector('image').setAttribute('transform', 'translate(0,' + (-4 * strength) + ')')
        card.querySelector('rect').setAttribute('stroke', strength > 0.48 ? '#c99d84' : '#36465b')
        card.querySelector('circle').setAttribute('fill', strength > 0.48 ? '#483941' : '#202b3a')
      }
    }, frame)
    await page.locator('svg').screenshot({ path: join(output, String(frame).padStart(2, '0') + '.png') })
  }
} finally {
  await browser.close()
}
