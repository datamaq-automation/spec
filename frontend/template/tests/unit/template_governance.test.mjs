// tests/unit/template_governance.test.mjs
import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import { spawnSync } from 'node:child_process'
import { accessSync, constants, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'
import { scanProject } from '../../scripts/test_god_components.mjs'

const __dirname = dirname(fileURLToPath(import.meta.url))
const TEMPLATE_ROOT = resolve(__dirname, '../..')

function runScriptFromCwd(scriptRelPath, args = [], cwd = '/') {
  return spawnSync(process.execPath, [join(TEMPLATE_ROOT, scriptRelPath), ...args], {
    cwd,
    encoding: 'utf8',
  })
}

describe('Template Governance (Fase 3a — TDD)', () => {
  it('1. existen AGENTS.md, README.md, run.sh (ejecutable) y scripts/ci.sh (ejecutable)', () => {
    const requiredDocs = ['AGENTS.md', 'README.md']
    for (const relPath of requiredDocs) {
      const fullPath = join(TEMPLATE_ROOT, relPath)
      assert.equal(existsSync(fullPath), true, `Falta el archivo requerido: ${relPath}`)
    }

    const requiredExecutables = ['run.sh', 'scripts/ci.sh']
    for (const relPath of requiredExecutables) {
      const fullPath = join(TEMPLATE_ROOT, relPath)
      assert.equal(existsSync(fullPath), true, `Falta el script ejecutable requerido: ${relPath}`)
      assert.doesNotThrow(
        () => accessSync(fullPath, constants.X_OK),
        `El script ${relPath} debe tener permiso de ejecución (+x)`
      )
    }
  })

  it('2. scripts/test_architecture.mjs documenta 14 baterías en su cabecera y resuelve la raíz sin depender de cwd', () => {
    const archPath = join(TEMPLATE_ROOT, 'scripts/test_architecture.mjs')
    const content = readFileSync(archPath, 'utf8')
    const headerBlock = content.split('\n').slice(0, 80).join('\n')

    assert.match(
      headerBlock,
      /\b14\./,
      'La cabecera de scripts/test_architecture.mjs debe documentar las 14 baterías (no solo 7)'
    )

    for (const externalCwd of ['/', dirname(TEMPLATE_ROOT)]) {
      const res = runScriptFromCwd('scripts/test_architecture.mjs', [], externalCwd)
      assert.equal(
        res.status,
        0,
        `test_architecture.mjs falló al ejecutarse desde cwd=${externalCwd}: ${res.stdout}\n${res.stderr}`
      )
      assert.match(res.stdout, /14\.\s+Cabecera de Path Relativo/)
    }
  })

  it('3. scripts/test_god_components.mjs detecta una función de 65 líneas sin truncar a 40 y resuelve la raíz sin depender de cwd', () => {
    const tmpProject = mkdtempSync(join(tmpdir(), 'god-func-test-'))
    try {
      const srcDir = join(tmpProject, 'src')
      mkdirSync(srcDir, { recursive: true })

      const bodyLines = Array.from({ length: 63 }, (_, i) => `  const v${i} = ${i}`).join('\n')
      const sampleCode = `// src/oversized.ts\nexport function oversizedFunction(): number {\n${bodyLines}\n  return 0\n}\n`
      writeFileSync(join(srcDir, 'oversized.ts'), sampleCode, 'utf8')

      const report = scanProject(tmpProject)
      const detected = report.godComponents.functions.find((fn) => fn.name === 'oversizedFunction')

      assert.ok(detected, 'Debe detectar oversizedFunction (65 líneas > maxFuncLines 60)')
      assert.ok(
        detected.linesCount >= 65,
        `El conteo de líneas no debe truncarse a 40 (recibido: ${detected.linesCount})`
      )
      assert.equal(detected.isGod, true)
    } finally {
      rmSync(tmpProject, { recursive: true, force: true })
    }

    for (const externalCwd of ['/', dirname(TEMPLATE_ROOT)]) {
      const res = runScriptFromCwd('scripts/test_god_components.mjs', ['--json'], externalCwd)
      assert.equal(
        res.status,
        0,
        `test_god_components.mjs falló desde cwd=${externalCwd}: ${res.stderr}`
      )
      const parsed = JSON.parse(res.stdout)
      assert.ok(
        parsed.summary.totalFilesAnalyzed > 0,
        `Debe analizar archivos del template desde cwd=${externalCwd}`
      )
    }
  })

  it('4. scripts/test_clean_design.mjs resuelve la raíz de frontend/ sin depender de cwd', () => {
    for (const externalCwd of ['/', dirname(TEMPLATE_ROOT)]) {
      const res = runScriptFromCwd('scripts/test_clean_design.mjs', ['--json'], externalCwd)
      assert.equal(
        res.status,
        0,
        `test_clean_design.mjs falló desde cwd=${externalCwd}: ${res.stderr}`
      )
      const parsed = JSON.parse(res.stdout)
      assert.equal(
        parsed.rootPath,
        TEMPLATE_ROOT,
        `rootPath debe resolver a ${TEMPLATE_ROOT} incluso desde cwd=${externalCwd}`
      )
    }
  })
})
