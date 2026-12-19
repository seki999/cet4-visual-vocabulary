import { expect, test } from '@playwright/test';

test('new List 10 honestly shows pending pictures and a pending Part 1', async ({page}) => {
  const missing: string[] = [];
  page.on('response', r => { if(r.status() === 404) missing.push(r.url()); });
  await page.setViewportSize({width:390,height:844});
  await page.goto('/#/learn/list10/speaking');
  await expect(page.getByText('配图待生成', {exact:true})).toBeVisible();
  await page.goto('/#/learn/list10/toeic');
  await expect(page.getByText('Part 1 图片题待配图后补齐；当前 Part 2–7 可正常练习。')).toBeVisible();
  await expect(page.getByRole('checkbox', {name:'Part 1',exact:true})).toBeDisabled();
  await expect(page.getByRole('checkbox', {name:'Part 2',exact:true})).toBeEnabled();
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
