import { expect, test } from "@playwright/test";
import { readFileSync } from "node:fs";
const lists = JSON.parse(readFileSync('public/data/manifest.json', 'utf8')).lists as {id:string}[];
const lastList = lists.at(-1)!.id, previousList = lists.at(-2)!.id;

for (const width of [360, 768, 1440]) {
  test(`List switcher stays aligned and works at ${width}px`, async ({ page }) => {
    await page.setViewportSize({ width, height: 900 });
    await page.goto('/#/learn/list01/dialogue');
    const group = page.getByRole('group', { name: '切换 List', exact: true });
    const previous = group.getByRole('button', { name: '上一个 List' });
    const next = group.getByRole('button', { name: '下一个 List' });
    const select = group.getByRole('combobox', { name: '切换 List' });
    await expect(select).toHaveValue('list01');
    await expect(page.getByText('正在使用网站内置内容。', { exact: true })).toBeVisible();
    await expect(previous).toBeDisabled();
    const boxes = await Promise.all([previous, select, next].map(el => el.boundingBox()));
    for (const box of boxes) {
      expect(box).not.toBeNull();
      expect(Math.abs(box!.y - boxes[0]!.y)).toBeLessThanOrEqual(1);
      expect(box!.height).toBe(42);
      expect(box!.x).toBeGreaterThanOrEqual(0);
      expect(box!.x + box!.width).toBeLessThanOrEqual(width);
    }
    if (width === 1440) {
      await group.screenshot({ path: 'test-results/list-switcher-desktop.png' });
    }
    if (width === 360) {
      await group.screenshot({ path: 'test-results/list-switcher-mobile.png' });
    }
    await next.click();
    await expect(page).toHaveURL(/list02\/dialogue$/);
    await select.selectOption(lastList);
    await expect(page).toHaveURL(new RegExp(lastList + '/dialogue$'));
    await expect(next).toBeDisabled();
    await previous.click();
    await expect(page).toHaveURL(new RegExp(previousList + '/dialogue$'));
  });
}
