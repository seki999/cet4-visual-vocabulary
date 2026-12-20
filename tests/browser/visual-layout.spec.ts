import { expect, test } from '@playwright/test';
import { readFileSync } from 'node:fs';

type VisualData = { words: Array<{wordId:string; word:string; scenes:Array<{id:string;template:string;nodes?:Array<{id:string;text:string}>}>;steps:Array<{scene:string}>}> };
const read = (list:string) => JSON.parse(readFileSync(`public/data/visual/${list}.json`,'utf8')) as VisualData;

async function inspectFlow(page: import('@playwright/test').Page) {
  return page.locator('.tpl-flow').evaluate((flow) => {
    const nodes = [...flow.querySelectorAll<HTMLElement>('.flow-node')];
    const problems:string[] = [];
    for (const node of nodes) {
      const box=node.getBoundingClientRect();
      if(getComputedStyle(node).opacity!=='1') problems.push('faded node');
      if(node.scrollWidth>node.clientWidth+1) problems.push('horizontal overflow');
      for(const text of node.querySelectorAll<HTMLElement>('.flow-word,.flow-zh,.flow-connection')) {
        const r=text.getBoundingClientRect();
        if(r.left<box.left||r.right>box.right+1||r.bottom>box.bottom+1) problems.push('text outside card');
      }
    }
    const boxes=nodes.map(n=>n.getBoundingClientRect());
    boxes.forEach((a,i)=>boxes.slice(i+1).forEach(b=>{
      if(Math.min(a.right,b.right)>Math.max(a.left,b.left)+1 && Math.min(a.bottom,b.bottom)>Math.max(a.top,b.top)+1) problems.push('overlapping cards');
    }));
    return problems;
  });
}

for(const width of [390,1440,3840]) {
  test(`long flow labels stay readable at ${width}px in both themes`,async({page})=>{
    await page.setViewportSize({width,height:width===390?844:1200});
    const data=read('list09'),index=data.words.findIndex(w=>w.wordId==='v000432');
    const word=data.words[index],scene=word.scenes.find(s=>s.template==='flow')!;
    await page.goto('/#/learn/list09/roots-visual');
    await expect(page.locator('.v-list li')).toHaveCount(50);
    await page.evaluate(i=>(window as unknown as {__visual:{player:{select(i:number):void}}}).__visual.player.select(i),index);
    await expect(page.getByRole('heading',{name:'narrate',exact:true})).toBeVisible();
    await page.evaluate(i=>(window as unknown as {__visual:{player:{seekStep(i:number):void}}}).__visual.player.seekStep(i),word.steps.findIndex(s=>s.scene===scene.id));
    await expect(page.locator('.flow-node')).toHaveCount(scene.nodes!.length);
    for(let theme=0;theme<2;theme++) {
      await expect(page.locator('.flow-word').last()).toHaveText('The teacher asked the student to narrate the experience in English.');
      await expect(page.locator('.flow-connection')).toHaveCount(2);
      expect(await inspectFlow(page)).toEqual([]);
      if(width===390) expect(await page.locator('.tpl-flow').evaluate(e=>e.scrollHeight-e.clientHeight)).toBeLessThanOrEqual(1);
      expect(await page.locator('.flow-word').last().evaluate(e=>parseFloat(getComputedStyle(e).fontSize))).toBeLessThanOrEqual(22);
      if(theme===0) await page.getByRole('button',{name:'切换深浅主题'}).click();
    }
    await page.locator('.tpl-flow').screenshot({path:`test-results/flow-${width}.png`});
  });
}

test('branching flow cards do not collide on a narrow screen',async({page})=>{
  await page.setViewportSize({width:390,height:844});
  const data=read('list08'),index=data.words.findIndex(w=>w.wordId==='v000360');
  const word=data.words[index],scene=word.scenes.find(s=>s.template==='flow')!;
  await page.goto('/#/learn/list08/roots-visual');
  await expect(page.locator('.v-list li')).toHaveCount(50);
  await page.evaluate(i=>(window as unknown as {__visual:{player:{select(i:number):void}}}).__visual.player.select(i),index);
  await expect(page.getByRole('heading',{name:'radar',exact:true})).toBeVisible();
  await page.evaluate(i=>(window as unknown as {__visual:{player:{seekStep(i:number):void}}}).__visual.player.seekStep(i),word.steps.findIndex(s=>s.scene===scene.id));
  await expect(page.locator('.flow-node')).toHaveCount(scene.nodes!.length);
  expect(await inspectFlow(page)).toEqual([]);
});
