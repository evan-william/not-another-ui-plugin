import { createRequire } from 'node:module'
import { execFile } from 'node:child_process'
import { mkdir, readFile, rename, writeFile } from 'node:fs/promises'
import { join, resolve } from 'node:path'
import { promisify } from 'node:util'

const require = createRequire(import.meta.url)
if (!process.argv[2]) {
  console.error('Usage: node tools/capture.mjs targets.json [cache-directory]')
  process.exit(2)
}
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright')
const targets = JSON.parse(await readFile(process.argv[2], 'utf8'))
const cache = resolve(process.argv[3] || '.reference-cache')
const desktop = { width: 1440, height: 900 }
const mobile = { width: 390, height: 844 }
const brandDomains = {
  Stripe: ['stripe.com'],
  Dropbox: ['dropbox.com'],
  Slack: ['slack.com'],
  Notion: ['notion.com'],
  GitHub: ['github.com'],
  Atlassian: ['atlassian.com'],
  Microsoft: ['code.visualstudio.com', 'microsoft.com'],
  Apple: ['apple.com'],
  Google: ['developer.android.com', 'google.com', 'about.google', 'design.google'],
  Meta: ['meta.com', 'about.fb.com'],
  Amazon: ['amazon.com', 'aboutamazon.com'],
  Netflix: ['netflix.com'],
  Spotify: ['spotify.com'],
  'Game UI': ['interfaceingame.com'],
}
const robots = new Map()
const run = promisify(execFile)

function isBrandUrl(value, brand) {
  const url = new URL(value)
  return url.protocol === 'https:' && brandDomains[brand]?.some(domain =>
    url.hostname === domain || url.hostname.endsWith('.' + domain))
}

async function loadRobots(origin) {
  try {
    const { stdout } = await run('curl', [
      '--silent', '--show-error', '--location', '--max-redirs', '4', '--max-time', '15',
      '--proto', '=https', '--proto-redir', '=https',
      '--write-out', '\n%{http_code} %{url_effective}', new URL('/robots.txt', origin).href,
    ], { maxBuffer: 1024 * 1024 })
    const split = stdout.lastIndexOf('\n')
    const [status, effectiveUrl] = stdout.slice(split + 1).trim().split(' ')
    if (status === '404' || status === '410') return []
    if (status !== '200' || new URL(effectiveUrl).origin !== origin) return null
    const body = stdout.slice(0, split)
    if (body.trimStart().startsWith('<')) return null
    let agents = []
    let rules = []
    let startedRules = false
    const wildcards = []
    const flush = () => {
      if (agents.includes('*')) wildcards.push(...rules)
      agents = []
      rules = []
      startedRules = false
    }
    for (const line of body.split(/\r?\n/)) {
      const match = line.split('#')[0].match(/^\s*([a-z-]+):\s*(.*?)\s*$/i)
      if (!match) continue
      const [, field, value] = match
      if (field.toLowerCase() === 'user-agent') {
        if (startedRules) flush()
        agents.push(value.toLowerCase())
      } else if (/^(disallow|allow)$/i.test(field) && agents.length) {
        startedRules = true
        if (value) rules.push({ allow: field.toLowerCase() === 'allow', value })
      }
    }
    flush()
    return wildcards
  } catch {
    return null
  }
}

async function permits(target) {
  const url = new URL(target)
  if (!robots.has(url.origin)) robots.set(url.origin, loadRobots(url.origin))
  const rules = await robots.get(url.origin)
  if (rules === null) return false
  const path = url.pathname + url.search
  const matches = rules.filter(rule => {
    const anchored = rule.value.endsWith('$')
    const pattern = (anchored ? rule.value.slice(0, -1) : rule.value)
      .split('*').map(part => part.replace(/[|\\{}()[\]^$+?.]/g, '\\$&')).join('.*')
    return new RegExp('^' + pattern + (anchored ? '$' : '')).test(path)
  })
  matches.sort((a, b) => b.value.length - a.value.length || Number(b.allow) - Number(a.allow))
  return matches[0]?.allow ?? true
}

async function open(browser, entry, viewport, recordVideo) {
  const context = await browser.newContext({
    viewport, locale: 'en-US', isMobile: viewport === mobile, hasTouch: viewport === mobile,
    ...(recordVideo ? { recordVideo } : {}),
  })
  const page = await context.newPage()
  page.on('framenavigated', frame => {
    if (frame === page.mainFrame() && frame.url() !== 'about:blank' && !isBrandUrl(frame.url(), entry.brand)) {
      void page.close().catch(() => {})
    }
  })
  await page.route('**/*', async route => {
    const request = route.request()
    const url = request.url()
    if (entry.brand === 'Game UI') {
      const source = new URL(url)
      if (!isBrandUrl(url, entry.brand) || request.resourceType() === 'media' ||
          /\.(mp[34]|m3u8|webm|wav|ogg|mov|m4[av])$/i.test(source.pathname)) {
        return route.abort()
      }
    }
    if (request.isNavigationRequest() && request.frame() === page.mainFrame()) {
      if (!isBrandUrl(url, entry.brand) || !(await permits(url))) return route.abort()
    }
    await route.continue()
  })
  try {
    const response = await page.goto(entry.url, { waitUntil: 'domcontentloaded', timeout: 18000 })
    if (!response?.ok() || !isBrandUrl(page.url(), entry.brand)) throw new Error('Page unavailable')
    const destination = new URL(page.url())
    if (/^\/(login|signin)(\/|$)/i.test(destination.pathname) &&
        destination.pathname !== new URL(entry.url).pathname) throw new Error('Redirected to sign-in')
    await page.locator('body').waitFor({ state: 'visible', timeout: 4000 })
    await page.evaluate(() => Promise.race([
      document.fonts.ready,
      new Promise(resolve => setTimeout(resolve, 900)),
    ]))
    await page.waitForTimeout(950)
    const access = await page.evaluate(() => document.title + ' ' + (document.body.innerText || '').slice(0, 500))
    if (/^404\b|page not found|verify you are human|access denied|captcha|unusual traffic|sign in to continue/i.test(access)) {
      throw new Error('Interruption or error page')
    }
    return { context, page }
  } catch (error) {
    await context.close()
    throw error
  }
}

async function measure(page) {
  return page.evaluate(() => {
    const pick = selector => {
      const visible = [...document.querySelectorAll(selector)].find(node => {
        const rect = node.getBoundingClientRect()
        return rect.width > 0 && rect.height > 0 && getComputedStyle(node).visibility !== 'hidden'
      })
      if (!visible) return null
      const css = getComputedStyle(visible)
      const rect = visible.getBoundingClientRect()
      return {
        width: Math.round(rect.width), height: Math.round(rect.height),
        font: css.fontFamily, size: css.fontSize, weight: css.fontWeight, lineHeight: css.lineHeight,
        color: css.color, background: css.backgroundColor, padding: css.padding, gap: css.gap,
        radius: css.borderRadius, shadow: css.boxShadow, duration: css.transitionDuration,
        easing: css.transitionTimingFunction, alignment: css.textAlign,
      }
    }
    const assetCount = selector => document.querySelectorAll(selector).length
    return {
      title: document.title.slice(0, 120), language: document.documentElement.lang,
      viewport: [innerWidth, innerHeight], scrollHeight: document.documentElement.scrollHeight,
      headings: assetCount('h1,h2'), images: assetCount('main img'), videos: assetCount('main video'),
      tables: assetCount('main table'), buttons: assetCount('main button'), main: pick('main,[role=main]'),
      heading: pick('main h1,h1'), action: pick('main button,main [role=button],main a[class*=cta]'),
      section: pick('main section,main article'), navigation: pick('header nav,nav'),
    }
  })
}

async function capture(browser, entry) {
  if (!/^[a-z0-9-]+$/.test(entry.id) || !isBrandUrl(entry.url, entry.brand)) throw new Error('Invalid target')
  if (!(await permits(entry.url))) throw new Error('robots.txt inaccessible or disallows this route')
  const folder = join(cache, entry.id)
  await mkdir(folder, { recursive: true })
  const { context, page } = await open(browser, entry, desktop, {
    dir: folder, size: { width: 960, height: 600 },
  })
  let metrics, url
  const video = page.video()
  try {
    url = page.url()
    if (entry.brand === 'Game UI') {
      await page.locator('article.item--image.item--screenshots').first().scrollIntoViewIfNeeded()
      await page.waitForTimeout(550)
    }
    metrics = await measure(page)
    if (!metrics.title || (!metrics.heading && !metrics.main && metrics.headings < 1)) throw new Error('No usable content')
    await page.screenshot({ path: join(folder, 'desktop.jpg'), quality: 82, timeout: 9000 })
    const scroll = count => page.evaluate(async frames => {
      for (let frame = 0; frame < frames; frame++) {
        window.scrollBy(0, Math.max(5, innerHeight * 0.075))
        await new Promise(resolve => setTimeout(resolve, 55))
      }
    }, count)
    await scroll(16)
    if (entry.brand === 'Game UI') {
      await page.screenshot({ path: join(folder, 'midpoint.jpg'), quality: 82, timeout: 9000 })
    }
    await scroll(16)
    await page.waitForTimeout(400)
  } finally {
    await context.close()
  }
  const videoPath = await video.path()
  await rename(videoPath, join(folder, 'scroll.webm'))
  const handset = await open(browser, entry, mobile)
  let mobileMetrics
  try {
    mobileMetrics = await measure(handset.page)
    await handset.page.screenshot({ path: join(folder, 'mobile.jpg'), quality: 82, timeout: 9000 })
  } finally {
    await handset.context.close()
  }
  const evidence = { ...entry, resolvedUrl: url, observedAt: new Date().toISOString().slice(0, 10),
    metrics: { desktop: metrics, mobile: mobileMetrics },
    media: ['desktop.jpg', 'mobile.jpg', 'scroll.webm',
      ...(entry.brand === 'Game UI' ? ['midpoint.jpg'] : [])],
  }
  await writeFile(join(folder, 'evidence.json'), JSON.stringify(evidence, null, 2) + '\n')
  return evidence
}

await mkdir(cache, { recursive: true })
const browser = await chromium.launch({
  ...(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}),
  headless: true, args: ['--mute-audio'],
})
const queue = [...targets]
const stalled = []
const workers = Number(process.env.CAPTURE_WORKERS || 4)
if (!Number.isInteger(workers) || workers < 1 || workers > 8) {
  await browser.close()
  throw new Error('CAPTURE_WORKERS must be an integer between 1 and 8')
}
try {
  await Promise.all(Array.from({ length: workers }, async () => {
    while (queue.length) {
      const entry = queue.shift()
      try {
        await readFile(join(cache, entry.id, 'evidence.json'))
        continue
      } catch {}
      try {
        const evidence = await capture(browser, entry)
        console.log('captured', evidence.id)
      } catch (error) {
        stalled.push({ ...entry, reason: String(error.message).split('\n')[0] })
        console.log('skipped', entry.id, stalled.at(-1).reason)
      }
    }
  }))
} finally {
  await browser.close()
  await writeFile(join(cache, process.env.CAPTURE_SKIP_FILE || 'skips.json'), JSON.stringify(stalled, null, 2) + '\n')
}
