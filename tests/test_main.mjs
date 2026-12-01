// Tests for the Becak Rush entry program.
// Run: node --test tests/   (Node 22, no dependencies)
import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readFileSync, writeFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');

function runMain(botDir, outDir) {
  return spawnSync('node', ['main.ts'], {
    cwd: root,
    env: { ...process.env, MAKEFUN_BOT_DIR: botDir, MAKEFUN_OUTPUT_DIR: outDir },
    encoding: 'utf8',
  });
}

test('main.ts copies POST.json to the output dir, twice, byte-identical', () => {
  const out1 = mkdtempSync(join(tmpdir(), 'becak-out1-'));
  const out2 = mkdtempSync(join(tmpdir(), 'becak-out2-'));
  try {
    const r1 = runMain(root, out1);
    assert.equal(r1.status, 0, `first run failed: ${r1.stderr}`);
    const r2 = runMain(root, out2);
    assert.equal(r2.status, 0, `second run failed: ${r2.stderr}`);
    const a = readFileSync(join(out1, 'POST.json'));
    const b = readFileSync(join(out2, 'POST.json'));
    assert.ok(a.equals(b), 'two runs must write identical bytes');
    assert.ok(a.equals(readFileSync(join(root, 'POST.json'))), 'output must equal the repo POST.json');
  } finally {
    rmSync(out1, { recursive: true, force: true });
    rmSync(out2, { recursive: true, force: true });
  }
});

test('POST.json at the repo root parses as a JSON object with a url string', () => {
  const parsed = JSON.parse(readFileSync(join(root, 'POST.json'), 'utf8'));
  assert.equal(typeof parsed, 'object');
  assert.ok(parsed !== null && !Array.isArray(parsed));
  assert.equal(typeof parsed.url, 'string');
});

test('main.ts refuses a POST.json that is not a JSON object', () => {
  const bot = mkdtempSync(join(tmpdir(), 'becak-bot-'));
  const out = mkdtempSync(join(tmpdir(), 'becak-out3-'));
  try {
    writeFileSync(join(bot, 'POST.json'), '["not", "an", "object"]');
    const r = runMain(bot, out);
    assert.notEqual(r.status, 0, 'a JSON array must fail');
    assert.match(r.stderr, /JSON object/);
  } finally {
    rmSync(bot, { recursive: true, force: true });
    rmSync(out, { recursive: true, force: true });
  }
});

test('the game file defines the 41-angkot goal and the three lanes', () => {
  const html = readFileSync(join(root, 'becak-rush.html'), 'utf8');
  assert.match(html, /GOAL_ANGKOT = 41/);
  assert.match(html, /LANES = \[300, 480, 660\]/);
  assert.match(html, /Jalan Sudirman/);
  assert.match(html, /function spawnWave/);
  assert.match(html, /function threat/);
});
