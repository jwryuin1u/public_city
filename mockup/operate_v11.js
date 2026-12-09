// 추가 기능 화면(index_v11.html)을 사람이 쓰는 속도로 조작해 단계별 화면과 영상을 저장한다.
// 실행: node operate_v11.js
// 결과: walkthrough_v11/NN_이름.png, walkthrough_v11/demo.webm
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ROOT = __dirname;
const OUT = path.join(ROOT, 'walkthrough_v11');
const PAUSE = 1500;
const file = (name, text) => ({ name, mimeType: 'application/octet-stream', buffer: Buffer.from(text, 'utf-8') });

(async () => {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    viewport: { width: 1360, height: 860 }, deviceScaleFactor: 2, locale: 'ko-KR', timezoneId: 'Asia/Seoul',
    recordVideo: { dir: OUT, size: { width: 1360, height: 860 } },
  });
  // 녹화용 커서 표시 (화면 파일에는 들어가지 않는다)
  await ctx.addInitScript(() => {
    window.addEventListener('DOMContentLoaded', () => {
      const c = document.createElement('div');
      c.style.cssText = 'position:fixed;left:0;top:0;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:rgba(23,23,23,.75);border:2px solid #fff;box-shadow:0 1px 4px rgba(0,0,0,.3);z-index:99999;pointer-events:none;transform:translate(680px,430px)';
      document.body.appendChild(c);
      window.addEventListener('mousemove', (e) => { c.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, true);
    });
  });
  const page = await ctx.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(String(e)));
  await page.goto('file://' + path.join(ROOT, 'index_v11.html'));

  const idle = () => page.waitForFunction(() => !document.body.classList.contains('busy'));
  const wait = (ms) => page.waitForTimeout(ms);
  const moveTo = async (sel) => {
    const loc = page.locator(sel).first();
    await loc.scrollIntoViewIfNeeded();
    await wait(250);
    const b = await loc.boundingBox();
    if (b) await page.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps: 28 });
    await wait(350);
  };
  const click = async (sel) => { await idle(); await moveTo(sel); await page.click(sel); await wait(500); };
  const pick = async (sel, v) => { await idle(); await moveTo(sel); await wait(300); await page.selectOption(sel, v); await wait(700); };
  const type = async (sel, text) => {
    await idle(); await moveTo(sel); await page.click(sel);
    await page.locator(sel).pressSequentially(text, { delay: 85 });
    await wait(400);
  };
  const choose = async (sel, f) => { await idle(); await moveTo(`label.file:has(${sel}) .btn`); await wait(500); await page.setInputFiles(sel, f); await wait(700); };
  let n = 0;
  const shot = async (name, opt = {}) => {
    await idle(); await wait(PAUSE);
    n += 1;
    const y = await page.evaluate(() => window.scrollY);
    if (opt.top !== false) { await page.evaluate(() => window.scrollTo(0, 0)); await wait(150); }
    await page.screenshot({ path: path.join(OUT, `${String(n).padStart(2, '0')}_${name}.png`), fullPage: true });
    if (opt.top !== false) await page.evaluate((v) => window.scrollTo(0, v), y);
  };

  // 1. 프로그램과 JSON 등록 → 새 항목이 화면에 나타남 (현업 사용자)
  await wait(1200);
  await shot('P1_파라미터_처음');
  await choose('#fpy', file('pipeline_연휴대응.py', 'DEFAULT_SETTINGS = {}\n'));
  await choose('#fjson', file('settings_연휴대응.json', '{"holiday_cover_days": 5}\n'));
  await choose('#fmeta', file('settings_설명.json', '{}\n'));
  await click('#reg');
  await idle();
  await moveTo('#v-holiday_cover_days');
  await shot('P1_새항목_자동표시');
  // 2. 반영 토글
  await click('#tg-online_mfg_max_months');
  await shot('P1_반영토글_끔');
  // 3. 템플릿
  await pick('#tpl', '연휴 전');
  await type('#tplname', '설 연휴 전');
  await click('#tplok');
  await shot('P1_템플릿_저장');

  // 4. 실행 전 확인·리마인드 (S&OP 담당자)
  await pick('#role', 'sop');
  await shot('R1_운영실행_예약');
  await click('#pre');
  await wait(900);
  await shot('R1_실행전확인_리마인드');
  await click('#fix');
  await click('#ack');
  await click('#go');
  await page.waitForSelector('#torv', { timeout: 20000 });
  await shot('R1_실행완료');

  // 5. 검토 리스트 → 질문 선택 → Teams 발송
  await click('#torv');
  await shot('R2_검토리스트');
  for (const k of [1, 2, 3, 5]) await click(`#ck-${k}`);
  await pick('#as-5', 'MD C');
  await shot('R2_질문선택_담당자지정');
  await click('#send');
  await idle();
  await moveTo('.tm');
  await shot('R2_Teams발송');
  await page.waitForFunction(() => document.body.innerText.includes('답변: 이동 제외'), null, { timeout: 15000 });
  await moveTo('#ck-1');
  await shot('R2_답변도착');
  await click('#approve');

  // 6. ERP 전달
  await click('nav button[data-p=erp]');
  await click('#recheck');
  await shot('R3_재고재확인');
  await click('#deliver');
  await page.waitForSelector('#retry', { timeout: 20000 });
  await shot('R3_반영결과');
  await click('#retry');
  await shot('R3_재전달');

  // 7. 이력 조회
  await click('nav button[data-p=agent]');
  await click('#q1');
  await page.waitForFunction(() => document.querySelectorAll('.bub.ai:not(.wait) .src').length === 1);
  await shot('이력조회_미배분사유');
  await click('#q2');
  await page.waitForFunction(() => document.querySelectorAll('.bub.ai:not(.wait) .src').length === 2);
  await wait(1800);
  await click('#q3');
  await page.waitForFunction(() => document.querySelectorAll('.bub.ai:not(.wait) .src').length === 3);
  await shot('이력조회_효과분석');
  await wait(1200);

  const video = page.video();
  await ctx.close();
  fs.renameSync(await video.path(), path.join(OUT, 'demo.webm'));
  await browser.close();
  console.log('shots', n, 'errors', errors.length, errors.slice(0, 3));
})();
