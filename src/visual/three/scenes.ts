// Turns JSON scene specs into Three.js content for the host: entity/action scenes, root trees and the memory palace.
import * as THREE from "three";
import type { HostContent } from "./host.ts";
import { buildModel, type Model } from "./models.ts";
import type { Beat3D, ModelSpec, SceneSpec, VisualWord } from "../types.ts";

export interface Live3D {
  content: HostContent;
  /** Apply a beat; returns the model id to focus (null = overview, undefined = keep). */
  setBeat(beat: number): string | null | undefined;
}

export function buildEntityScene(spec: Extract<SceneSpec, { template: "object3d" | "action3d" }>): Live3D {
  const root = new THREE.Group();
  const live: { spec: ModelSpec; model: Model; wrap: THREE.Group }[] = [];
  for (const m of spec.models) {
    const model = buildModel(m.kind, m.options ?? {});
    const wrap = new THREE.Group();
    wrap.add(model.object);
    wrap.position.set(...(m.pos ?? [0, 0, 0]));
    wrap.scale.setScalar(m.scale ?? 1);
    wrap.rotation.y = m.rot ?? 0;
    wrap.userData.pick = { title: m.label || m.kind, info: m.info };
    root.add(wrap);
    live.push({ spec: m, model, wrap });
  }
  let beat: Beat3D = spec.beats[0] ?? {};
  let beatStart = 0;
  let now = 0;
  return {
    content: {
      root,
      ground: spec.ground,
      sky: spec.sky,
      labels: live.map(({ spec: m, wrap }) => ({ object: wrap, text: m.label })),
      pickables: live.map((l) => l.wrap),
      focus: Object.fromEntries(live.map((l) => [l.spec.id, l.wrap])),
      update: (t) => {
        now = t;
        for (const { spec: m, model } of live) {
          const applies = beat.focus == null || beat.focus === m.id;
          model.update?.({ t, bt: t - beatStart, action: applies ? beat.action : undefined, focused: beat.focus === m.id });
        }
      },
    },
    setBeat(n) {
      beat = spec.beats[Math.min(n, spec.beats.length - 1)] ?? {};
      beatStart = now;
      return beat.focus ?? null;
    },
  };
}

/** Canvas texture with a word written on it, for pedestals and tree leaves. */
function wordTexture(text: string, sub: string, color: string) {
  const canvas = document.createElement("canvas");
  canvas.width = 512;
  canvas.height = 192;
  const ctx = canvas.getContext("2d")!;
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.roundRect(6, 6, 500, 180, 36);
  ctx.fill();
  ctx.fillStyle = "#ffffff";
  ctx.textAlign = "center";
  ctx.font = "bold 72px 'Segoe UI', sans-serif";
  ctx.fillText(text, 256, 92, 470);
  ctx.font = "40px 'Microsoft YaHei', sans-serif";
  ctx.fillText(sub, 256, 156, 470);
  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  return texture;
}
function card(text: string, sub: string, color: string, width = 1.6) {
  const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: wordTexture(text, sub, color), transparent: true }));
  sprite.scale.set(width, width * 0.375, 1);
  return sprite;
}

export function buildRootTree(spec: Extract<SceneSpec, { template: "tree3d" }>): Live3D {
  const root = new THREE.Group();
  const bark = new THREE.MeshStandardMaterial({ color: "#7a5432", roughness: 0.9 });
  const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.32, 2.2, 14), bark);
  trunk.position.y = 1.1;
  trunk.castShadow = true;
  root.add(trunk);
  const roots = new THREE.Group();
  for (let i = 0; i < 5; i++) {
    const r = new THREE.Mesh(new THREE.ConeGeometry(0.08, 0.9, 6), bark);
    r.position.set(Math.cos(i * 1.26) * 0.3, 0.1, Math.sin(i * 1.26) * 0.3);
    r.rotation.set(Math.sin(i * 1.26) * 1.2, 0, -Math.cos(i * 1.26) * 1.2);
    roots.add(r);
  }
  root.add(roots);
  const base = card(spec.root, spec.zh, "#8a5a2b", 1.8);
  base.position.set(0, 2.6, 0);
  root.add(base);
  const branches = spec.branches.map((b, i) => {
    const angle = (i / Math.max(1, spec.branches.length)) * Math.PI * 2 + 0.6;
    const g = new THREE.Group();
    const limb = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.1, 1.8, 8), bark);
    limb.geometry.translate(0, 0.9, 0);
    limb.rotation.z = -0.9;
    const leaves = new THREE.Mesh(new THREE.IcosahedronGeometry(0.45, 0), new THREE.MeshStandardMaterial({ color: "#5fae4a", flatShading: true }));
    leaves.position.set(1.45, 1.05, 0);
    const label = card(b.word, b.zh + (b.rule ? " · " + b.rule : ""), "#2f7a4a", 2);
    label.position.set(1.5, 1.85, 0);
    g.add(limb, leaves, label);
    g.position.y = 1.6 + i * 0.35;
    g.rotation.y = angle;
    g.scale.setScalar(0.001);
    g.userData.pick = { title: b.word, info: `${b.word}：${b.zh}${b.rule ? "（" + b.rule + "）" : ""}` };
    root.add(g);
    return g;
  });
  let shown = 0, highlight = -1;
  return {
    content: {
      root,
      labels: [],
      pickables: branches,
      focus: { root: trunk },
      ground: "#a6c48a",
      zoom: 1.2,
      update: (t, dt) => {
        branches.forEach((g, i) => {
          const goal = i < shown ? (i === highlight ? 1.15 : 1) : 0.001;
          const s = g.scale.x + (goal - g.scale.x) * Math.min(1, dt * 4);
          g.scale.setScalar(s);
        });
        root.rotation.y = Math.sin(t * 0.3) * 0.25;
      },
    },
    setBeat(n) {
      // Revealed branches never shrink within a word; the beat names the highlighted branch.
      shown = Math.max(shown, Math.min(n, spec.branches.length));
      highlight = n - 1;
      return null;
    },
  };
}

/** Memory palace: every record of the list stands on a pedestal along a spiral gallery. */
export function buildPalace(words: VisualWord[], current: number): Live3D & { select(index: number): void } {
  const root = new THREE.Group();
  const floor = new THREE.Mesh(new THREE.CylinderGeometry(14, 14, 0.2, 64), new THREE.MeshStandardMaterial({ color: "#e9e1d3" }));
  floor.position.y = -0.1;
  root.add(floor);
  const colors = ["#335cbe", "#2f7a4a", "#a0522d", "#8a3ea8", "#b5223b"];
  const stands = words.map((w, i) => {
    const angle = i * 0.55;
    const radius = 3 + i * 0.2;
    const g = new THREE.Group();
    const pedestal = new THREE.Mesh(new THREE.CylinderGeometry(0.45, 0.55, 0.8, 16), new THREE.MeshStandardMaterial({ color: "#f8f5ef" }));
    pedestal.position.y = 0.4;
    pedestal.castShadow = true;
    g.add(pedestal);
    if (w.emblem) {
      try {
        const emblem = buildModel(w.emblem).object;
        const box = new THREE.Box3().setFromObject(emblem);
        const size = box.getSize(new THREE.Vector3());
        emblem.scale.setScalar(0.8 / Math.max(size.x, size.y, size.z, 0.01));
        emblem.position.y = 0.8;
        g.add(emblem);
      } catch {
        // An unknown emblem leaves only the word card.
      }
    }
    const label = card(w.word, w.meaning, colors[i % colors.length], 1.5);
    label.position.y = 2.1;
    g.add(label);
    g.position.set(Math.cos(angle) * radius, 0, Math.sin(angle) * radius);
    g.userData.pick = { title: w.word, info: `${w.word} ${w.partOfSpeech} ${w.meaning}`, index: i };
    root.add(g);
    return g;
  });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.7, 0.05, 8, 40), new THREE.MeshBasicMaterial({ color: "#ffb703" }));
  ring.rotation.x = Math.PI / 2;
  root.add(ring);
  let selected = current;
  const live = {
    content: {
      root,
      labels: [],
      pickables: stands,
      focus: Object.fromEntries(stands.map((s, i) => [String(i), s])),
      ground: null,
      sky: "#f3efe6",
      update: (t: number) => {
        const s = stands[selected];
        if (s) ring.position.set(s.position.x, 0.85 + Math.sin(t * 3) * 0.05, s.position.z);
      },
    } satisfies HostContent,
    setBeat: () => String(selected),
    select(index: number) {
      selected = index;
    },
  };
  return live;
}
