import { expect, test } from '@playwright/test';

test('List 10 photos and TOEIC Part 1 work in learning and exam modes', async ({page}) => {
  const missing: string[] = [];
  page.on('response', r => { if(r.status() === 404) missing.push(r.url()); });
  await page.setViewportSize({width:390,height:844});
  await page.goto('/#/learn/list10/speaking');
  const wordImage = page.getByRole('img').first();
  await expect(wordImage).toHaveAttribute('src', /v000451\.webp$/);
  await expect.poll(() => wordImage.evaluate((image) => (image as HTMLImageElement).naturalWidth)).toBeGreaterThan(0);
  await page.goto('/#/learn/list10/toeic');
  await expect(page.getByRole('checkbox', {name:'Part 1',exact:true})).toBeEnabled();
  await expect(page.getByText('Part 1 图片题待配图后补齐；当前 Part 2–7 可正常练习。')).toHaveCount(0);
  for (const part of [2,3,4,5,6,7]) {
    await page.getByRole('checkbox', {name:`Part ${part}`,exact:true}).uncheck();
  }
  await expect(page.getByRole('heading', {name:'播放学习模式 · 1 题',exact:true})).toBeVisible();
  const photo = page.getByRole('img', {name:'本题照片'});
  await expect(photo).toHaveAttribute('src', /v000453\.webp$/);
  await expect.poll(() => photo.evaluate((image) => (image as HTMLImageElement).naturalWidth)).toBeGreaterThan(0);
  await page.getByRole('button', {name:'开始模拟考试',exact:true}).click();
  await expect(page.getByRole('region', {name:'模拟考试'}).getByRole('img', {name:'本题照片'})).toBeVisible();
  await page.getByRole('radio').first().check();
  await page.getByRole('button', {name:'交卷',exact:true}).click();
  await expect(page.getByRole('heading', {name:/练习结果 1 \/ 1/})).toBeVisible();
  expect(missing).toEqual([]);
});

test('new Lists retain playable complete text and authored visual scenes', async ({page}) => {
  for(const [listId,count] of [['list09',50],['list10',13]] as const) {
    await page.goto(`/#/learn/${listId}/dialogue`);
    await expect(page.getByText(new RegExp(`已识别 ${count} 组八行内容；0 行非标准格式`))).toBeVisible();
    await page.goto(`/#/learn/${listId}/roots-visual`);
    await expect(page.locator('.v-list li')).toHaveCount(count);
    await expect(page.locator('.visual-stage')).toBeVisible();
    await page.locator('.v-list li').last().click();
    await expect(page.locator('.visual-stage')).toBeVisible();
  }
});
