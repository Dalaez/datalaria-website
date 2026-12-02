#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
scripts/build_mega_bundle_mermaid_pngs.py
=========================================
Verifica en Microsoft Edge headless (con mermaid@10 exacto de Hugo) los 3
diagramas Mermaid ES y los 3 EN de Executive Decision Packs, y genera sus .png
de respaldo ADR-028 para Dev.to y CoderLegion.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parents[1]
ES_DIR = REPO_ROOT / "content" / "es" / "posts" / "executive-decision-packs-framework-cuantitativo"
EN_DIR = REPO_ROOT / "content" / "en" / "posts" / "executive-decision-packs-quantitative-framework"
EDGE_EXE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")

DIAGRAMS = {
    "es": {
        "ecosystem-architecture-flow.png": """flowchart TD
    subgraph S1["SUITE 01 · ESTRATEGIA CORPORATIVA Y MBA"]
        direction LR
        P1["PESTEL Cuantitativo\\nSeveridad y Volatilidad"] --> P2["Porter 5 Fuerzas\\nAtractivo y Moat"]
        P2 --> P3["DAFO-CAME Vectorial\\nPostura Cartesiana"]
        P3 --> P4["BCG Dinámica\\nFlujo de Caja Libre"]
        P4 --> P5["McKinsey / GE 3x3\\nAsignación de CAPEX"]
    end

    subgraph S2["SUITE 02 · TOMA DE DECISIONES Y PRIORIZACIÓN"]
        direction LR
        D1["Matriz DAR CMMI\\nCriterios Veto y Trade-offs"] --> D2["Matriz RICE / ICE\\nCapacidad Neta de Squads"]
        D2 --> D3["Business Case Financiero\\nVAN, TIR y Tornado"]
    end

    subgraph S3["SUITE 03 · CONTROL OPERATIVO Y PMBOK"]
        direction LR
        O1["Matriz RACI\\nBalance de Carga FTE"] --> O2["Matriz AMFE\\nNPR y Severidad Crítica"]
        O2 --> O3["PERT 3 Puntos\\nDistribución Beta y Buffers"]
        O3 --> O4["Cuadro EVM Curva S\\nCPI, SPI y EAC Estocástico"]
        O4 --> O5["Stock de Seguridad ROP\\nFactor Z y Circulante"]
    end

    S1 -->|"Directrices Estratégicas y Techo CAPEX"| S2
    S2 -->|"Iniciativas Validadas, BAC y Proveedores"| S3
    S3 -->|"Ejecución Real, ROIC y Caja Liberada"| BR["COMITÉ DE DIRECCIÓN / BOARD\\nGobernanza Unificada, Retorno Auditado y Recalibración Anual"]

    style S1 fill:#FEF2F2,stroke:#EF4444,stroke-width:2px,color:#0F172A
    style S2 fill:#FFFBEB,stroke:#F59E0B,stroke-width:2px,color:#0F172A
    style S3 fill:#ECFDF5,stroke:#10B981,stroke-width:2px,color:#0F172A
    style P1 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P2 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P3 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P4 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P5 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style D1 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style D2 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style D3 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style O1 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O2 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O3 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O4 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O5 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style BR fill:#1E293B,stroke:#0284C7,stroke-width:2.5px,color:#FFFFFF""",

        "tool-3-layer-anatomy.png": """flowchart LR
    IN["ENTRADAS AUDITADAS\\nCeldas desbloqueadas\\ny validación estricta"] --> C1["CAPA 1 · MOTOR CUANTITATIVO\\nExcel (.xlsx) y Google Sheets\\nFórmulas dinámicas sin VBA\\nChecksum de integridad Sum w = 1.00"]
    C1 --> C2["CAPA 2 · DECK C-LEVEL 16:9\\nPowerPoint Widescreen\\nPirámide de Minto y Action Titles\\nBoardroom Decision Gateway"]
    C2 --> C3["CAPA 3 · GUÍA METODOLÓGICA PDF\\nEcuaciones y pruebas de estrés\\nMatriz de defensa ante el CFO\\nCasos prácticos resueltos"]
    C3 --> OUT["MANDATO VINCULANTE\\nVotación informada en\\nComité de Dirección"]

    style IN fill:#1E293B,stroke:#64748B,stroke-width:2px,color:#F8FAFC
    style C1 fill:#0F172A,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    style C2 fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#FFFFFF
    style C3 fill:#0F172A,stroke:#A855F7,stroke-width:2px,color:#FFFFFF
    style OUT fill:#1E293B,stroke:#F59E0B,stroke-width:2px,color:#F8FAFC""",

        "executive-impact-metrics.png": """flowchart TD
    HUB["IMPACTO DIRECTIVO DE LOS EXECUTIVE DECISION PACKS"]
    HUB --> M1["-70% Tiempo en Comités\\nDe semanas de debate a\\ndecisiones en 30 minutos"]
    HUB --> M2[">95% Ahorro en Consultoría\\nSustituye entregables genéricos\\ny retiene el motor in-house"]
    HUB --> M3["+3.5x Detección Temprana\\nAlertas predictivas vía EVM\\nantes del cierre contable"]
    HUB --> M4["-45% Desvíos de Cronograma\\nEstimación estocástica Beta\\ncalibrada con PERT 3 Puntos"]

    style HUB fill:#0F172A,stroke:#38BDF8,stroke-width:2.5px,color:#FFFFFF
    style M1 fill:#0F172A,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    style M2 fill:#0F172A,stroke:#3B82F6,stroke-width:2px,color:#FFFFFF
    style M3 fill:#0F172A,stroke:#F59E0B,stroke-width:2px,color:#FFFFFF
    style M4 fill:#0F172A,stroke:#A855F7,stroke-width:2px,color:#FFFFFF""",
    },
    "en": {
        "ecosystem-architecture-flow.png": """flowchart TD
    subgraph S1["SUITE 01 · MBA CORPORATE STRATEGY"]
        direction LR
        P1["Quantitative PESTEL\\nSeverity and Volatility"] --> P2["Porter 5 Forces\\nMoat and Attractiveness"]
        P2 --> P3["Vectorial SWOT-TOWS\\nCartesian Posture"]
        P3 --> P4["Dynamic BCG Matrix\\nFree Cash Flow Balance"]
        P4 --> P5["McKinsey / GE 3x3\\nCAPEX Allocation"]
    end

    subgraph S2["SUITE 02 · DECISION MAKING AND PRIORITIZATION"]
        direction LR
        D1["CMMI DAR Matrix\\nVeto Gates and Trade-offs"] --> D2["RICE / ICE Matrix\\nNet Squad Capacity"]
        D2 --> D3["Financial Business Case\\nNPV, IRR and Tornado"]
    end

    subgraph S3["SUITE 03 · PMBOK OPERATIONAL CONTROL"]
        direction LR
        O1["RACI Workload Matrix\\nFTE Capacity Balance"] --> O2["FMEA Risk Matrix\\nRPN and Critical Severity"]
        O2 --> O3["Stochastic 3-Point PERT\\nBeta Distribution and Buffers"]
        O3 --> O4["EVM S-Curve Dashboard\\nCPI, SPI and Stochastic EAC"]
        O4 --> O5["Safety Stock and ROP\\nZ-Factor and Working Capital"]
    end

    S1 -->|"Strategic Mandates and CAPEX Ceilings"| S2
    S2 -->|"Validated Initiatives, BAC and Vendors"| S3
    S3 -->|"Actual Execution, ROIC and Cash Flow"| BR["EXECUTIVE COMMITTEE / BOARD\\nUnified Governance, Audited Return and Annual Recalibration"]

    style S1 fill:#FEF2F2,stroke:#EF4444,stroke-width:2px,color:#0F172A
    style S2 fill:#FFFBEB,stroke:#F59E0B,stroke-width:2px,color:#0F172A
    style S3 fill:#ECFDF5,stroke:#10B981,stroke-width:2px,color:#0F172A
    style P1 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P2 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P3 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P4 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style P5 fill:#0F172A,stroke:#EF4444,stroke-width:1.5px,color:#FFFFFF
    style D1 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style D2 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style D3 fill:#0F172A,stroke:#F59E0B,stroke-width:1.5px,color:#FFFFFF
    style O1 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O2 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O3 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O4 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style O5 fill:#0F172A,stroke:#10B981,stroke-width:1.5px,color:#FFFFFF
    style BR fill:#1E293B,stroke:#0284C7,stroke-width:2.5px,color:#FFFFFF""",

        "tool-3-layer-anatomy.png": """flowchart LR
    IN["AUDITED INPUTS\\nUnlocked cells and\\nstrict data validation"] --> C1["LAYER 1 · QUANTITATIVE ENGINE\\nExcel (.xlsx) and Google Sheets\\nZero-VBA dynamic arrays\\nIntegrity checksum Sum w = 1.000"]
    C1 --> C2["LAYER 2 · C-LEVEL 16:9 DECK\\nPowerPoint Widescreen\\nMinto Pyramid and Action Titles\\nBoardroom Decision Gateway"]
    C2 --> C3["LAYER 3 · METHODOLOGY PDF GUIDE\\nEquations and financial stress tests\\nHostile CFO objection playbook\\nEnd-to-end solved case studies"]
    C3 --> OUT["BINDING MANDATE\\nAudited voting in\\nBoardroom Committee"]

    style IN fill:#1E293B,stroke:#64748B,stroke-width:2px,color:#F8FAFC
    style C1 fill:#0F172A,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    style C2 fill:#0F172A,stroke:#38BDF8,stroke-width:2px,color:#FFFFFF
    style C3 fill:#0F172A,stroke:#A855F7,stroke-width:2px,color:#FFFFFF
    style OUT fill:#1E293B,stroke:#F59E0B,stroke-width:2px,color:#F8FAFC""",

        "executive-impact-metrics.png": """flowchart TD
    HUB["EXECUTIVE IMPACT OF EXECUTIVE DECISION PACKS"]
    HUB --> M1["-70% Deliberation Cycle\\nFrom weeks of debate to\\nbinding decisions in 30 mins"]
    HUB --> M2[">95% Advisory Fee Savings\\nReplaces generic slide decks\\nand keeps engines in-house"]
    HUB --> M3["+3.5x Early Budget Alerts\\nPredictive EVM warnings\\nprior to quarter close"]
    HUB --> M4["-45% Schedule Slippage\\nStochastic Beta estimation\\ncalibrated via 3-Point PERT"]

    style HUB fill:#0F172A,stroke:#38BDF8,stroke-width:2.5px,color:#FFFFFF
    style M1 fill:#0F172A,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    style M2 fill:#0F172A,stroke:#3B82F6,stroke-width:2px,color:#FFFFFF
    style M3 fill:#0F172A,stroke:#F59E0B,stroke-width:2px,color:#FFFFFF
    style M4 fill:#0F172A,stroke:#A855F7,stroke-width:2px,color:#FFFFFF""",
    },
}

NODE_RENDER_SCRIPT = r"""
const fs = require('fs');
const path = require('path');
const os = require('os');
const { spawn } = require('child_process');

const [edgeExe, jobsJsonPath] = process.argv.slice(2);
const jobs = JSON.parse(fs.readFileSync(jobsJsonPath, 'utf8'));
const sleep = ms => new Promise(r => setTimeout(r, ms));

class Cdp {
  constructor(url) {
    this.ws = new WebSocket(url);
    this.id = 0;
    this.cb = new Map();
    this.ready = new Promise(r => this.ws.addEventListener('open', r));
    this.ws.addEventListener('message', ev => {
      const m = JSON.parse(ev.data);
      if (m.id && this.cb.has(m.id)) {
        const { resolve, reject } = this.cb.get(m.id);
        this.cb.delete(m.id);
        m.error ? reject(new Error(m.error.message)) : resolve(m.result);
      }
    });
  }
  send(method, params = {}) {
    return new Promise((resolve, reject) => {
      const id = ++this.id;
      this.cb.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  close() { try { this.ws.close(); } catch {} }
}

(async () => {
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'edge-mermaid-'));
  const port = 9325;
  const proc = spawn(edgeExe, [
    '--headless=new',
    '--disable-gpu',
    '--no-first-run',
    '--no-default-browser-check',
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${userDataDir}`,
    '--window-size=1600,1200',
    'about:blank'
  ], { stdio: 'ignore' });

  let wsUrl = null;
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${port}/json/list`);
      const list = await res.json();
      const page = list.find(t => t.type === 'page');
      if (page && page.webSocketDebuggerUrl) { wsUrl = page.webSocketDebuggerUrl; break; }
    } catch {}
    await sleep(250);
  }
  if (!wsUrl) throw new Error('Edge CDP failed to start');

  const cdp = new Cdp(wsUrl);
  await cdp.ready;
  await cdp.send('Page.enable');
  await cdp.send('Runtime.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', {
    width: 1600, height: 1200, deviceScaleFactor: 2, mobile: false
  });

  for (const job of jobs) {
    const html = `<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  html, body { margin: 0; padding: 0; background: #ffffff; font-family: sans-serif; }
  #wrap { width: 1200px; padding: 32px 36px; background: #ffffff; box-sizing: border-box; }
  .mermaid { width: 100%; text-align: center; }
  .mermaid svg { width: 100% !important; max-width: 1128px !important; height: auto !important; }
</style>
</head>
<body>
<div id="wrap"><div class="mermaid" id="mmd">${job.code.replace(/</g, '&lt;').replace(/>/g, '&gt;')}</div></div>
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
  mermaid.initialize({
    startOnLoad: false,
    theme: 'neutral',
    fontFamily: 'sans-serif',
    flowchart: { useMaxWidth: true, htmlLabels: true, nodeSpacing: 32, rankSpacing: 46, padding: 18 }
  });
  try {
    await mermaid.run({ querySelector: '#mmd' });
    window.__MMD_DONE = { ok: true, svgCount: document.querySelectorAll('#mmd svg').length, text: document.body.innerText };
  } catch (e) {
    window.__MMD_DONE = { ok: false, error: String(e), text: document.body.innerText };
  }
</script>
</body>
</html>`;
    const tmpHtml = path.join(userDataDir, `${job.id}.html`);
    fs.writeFileSync(tmpHtml, html, 'utf8');
    const fileUrl = 'file:///' + tmpHtml.replace(/\\/g, '/');
    await cdp.send('Page.navigate', { url: fileUrl });

    let status = null;
    for (let i = 0; i < 60; i++) {
      const r = await cdp.send('Runtime.evaluate', { expression: 'window.__MMD_DONE', returnByValue: true });
      if (r.result && r.result.value) { status = r.result.value; break; }
      await sleep(250);
    }
    if (!status || !status.ok || status.svgCount !== 1 || /Syntax error/i.test(status.text || '')) {
      throw new Error(`Mermaid render failed for ${job.id}: ${JSON.stringify(status)}`);
    }
    await sleep(150);
    const rectRes = await cdp.send('Runtime.evaluate', {
      expression: '(() => { const r = document.getElementById("wrap").getBoundingClientRect(); return { x: Math.max(0, Math.floor(r.left)), y: Math.max(0, Math.floor(r.top)), width: Math.ceil(r.width), height: Math.ceil(r.height), scale: 1 }; })()',
      returnByValue: true
    });
    const clip = rectRes.result.value;
    if (clip.width < 100 || clip.height < 50) {
      throw new Error(`Unexpected bounding box for ${job.id}: ${JSON.stringify(clip)}`);
    }
    const shot = await cdp.send('Page.captureScreenshot', { format: 'png', clip });
    fs.mkdirSync(path.dirname(job.outPath), { recursive: true });
    fs.writeFileSync(job.outPath, Buffer.from(shot.data, 'base64'));
    console.log(`Rendered ${job.id} -> ${job.outPath} (${clip.width}x${clip.height} @2x)`);
  }

  cdp.close();
  try { proc.kill(); } catch {}
  try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch {}
})().catch(err => {
  console.error(err);
  process.exit(1);
});
"""


def main() -> None:
    if not EDGE_EXE.exists():
        raise FileNotFoundError(f"Edge not found at {EDGE_EXE}")
    jobs = []
    for lang, out_dir in (("es", ES_DIR), ("en", EN_DIR)):
        for fname, code in DIAGRAMS[lang].items():
            jobs.append({
                "id": f"{lang}_{fname.replace('.png', '')}",
                "code": code,
                "outPath": str(out_dir / fname),
            })

    with tempfile.TemporaryDirectory() as tmpd:
        tmp_dir = Path(tmpd)
        jobs_json = tmp_dir / "jobs.json"
        script_js = tmp_dir / "render_mermaid.cjs"
        jobs_json.write_text(json.dumps(jobs, ensure_ascii=False, indent=2), encoding="utf-8")
        script_js.write_text(NODE_RENDER_SCRIPT, encoding="utf-8")
        res = subprocess.run(
            ["node", str(script_js), str(EDGE_EXE), str(jobs_json)],
            cwd=str(REPO_ROOT),
            check=False,
        )
        if res.returncode != 0:
            sys.exit(res.returncode)

    for j in jobs:
        p = Path(j["outPath"])
        with Image.open(p) as im:
            print(f"Verified PNG: {p.relative_to(REPO_ROOT)} size={im.size}")


if __name__ == "__main__":
    main()
