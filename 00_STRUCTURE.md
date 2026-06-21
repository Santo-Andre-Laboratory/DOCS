# Meu-Lab — Estrutura Geral

309 arquivos úteis. Sem `.DS_Store`. Sem lixo.

## Camadas

```text
Meu-Lab/
│
├── Belief Layer (00–08, 11)
│   ├── 00_STRUCTURE.md                          ← este arquivo
│   ├── 01_UNIVERSAL_INBOX_V1.md
│   ├── 02_UNIVERSAL_INBOX_V2.md
│   ├── 03_UNIVERSAL_INBOX_V3.md                 ← Awakening Layer
│   ├── 04_DYNAMIC_PROJECTIONS.md                ← Abstraction Ladder
│   ├── 05_ATTENTION_FIELD.md                    ← Attention Field
│   ├── 06_CLI_FOUNDERS_GUIDE.md                 ← CLI `lab`
│   ├── 07_MANHATTAN_FLEET_CANON.md              ← Fleet Canon
│   ├── 08_MONGO_AS_INVISIBLE_PROJECTION.md      ← Mongo como projeção invisível
│   ├── 11_VISION.md                             ← visão canônica (8 seções)
│   ├── 12_TERMINOLOGY_TRANSITION.md             ← mapa de eras terminológicas
│   ├── 13_DEVIN_WEB_LAB_INTEGRATION.md          ← match Devin Web ↔ Meu-Lab
│   ├── 14_LAB_ACP_AGENT_PLAN.md                 ← agente ACP local, ledger-triggered
│   ├── 15_LAB_CLOCK.md                          ← relógio UTC sobre o ledger (metrônomo, não executor)
│   └── 16_LAB_PRODUCTION_RUNBOOK.md             ← da primeira semana ao Lab sempre ligado
│
├── Process Layer (09)
│   └── 09_processes/lab/                          ← doutrina operacional atual
│       ├── README.md                            ← entrada da doc operacional
│       ├── REGISTER_DOCTRINE.md                 ← slots universais
│       ├── CONTENT_ADDRESSABLE_COMPOSITION.md   ← content vs envelope, hash
│       ├── FIELD_COMPLETION_RULES.md            ← completude forte/fraca
│       ├── ACTIVATION_STATES.md                 ← estados de lifecycle
│       ├── PROCESS_CATALOG.md                   ← catálogo hiperlinkado
│       ├── CURRENT_RUNNABLE_PROCESSES.md        ← snapshot gerado
│       ├── MCP_TOOLS.md                         ← design draft de ferramentas MCP
│       ├── processes/                           ← contratos canônicos
│       │   ├── TEMPLATE.md
│       │   ├── memory-register.v1.md            ← content, kind: memory
│       │   ├── route-to-devin.v1.md             ← envelope, kind: external_execution_route
│       │   ├── devin-session.v1.md              ← deprecated; replaced by route-to-devin
│       │   ├── worker-run.v1.md                 ← content, kind: execution
│       │   ├── research-experiment.v1.md        ← content
│       │   ├── schedule-target.v1.md            ← envelope
│       │   ├── evidence-closure.v1.md           ← evidence
│       │   ├── github-check.v1.md               ← effect
│       │   └── notification.v1.md               ← effect
│       └── examples/
│           ├── composition-by-hash.md           ← exemplo ouro
│           ├── research-experiment.route-to-devin.md  ← content + envelope (Devin)
│           ├── devin-session.complete.md
│           ├── devin-session.missing-evidence.md
│           ├── github-check.complete.md
│           └── memory-register.raw.md
│
├── Formal Layer (10)
│   └── 10_FORMAL_FOUNDATIONS_OF_LOGLINE.md      ← base matemática/institucional
│
├── Research Layer (10_research)
│   ├── 01_RESEARCH_PROFILE.act.json
│   ├── 02_RESEARCH_MILESTONES.act.json
│   ├── 03_SHORT_TERM_ACTIONS.act.json
│   └── fronts/                                  ← 10 frentes de pesquisa
│       ├── auditable-mathematical-simulation/
│       ├── aux-to-pack-emergence/
│       ├── epistemic-field-computing/
│       ├── failure-ecology/
│       ├── ghost-records/
│       ├── human-ai-relay-as-actstream/
│       ├── if-doubt-as-engine/
│       ├── pre-ghost-immune-recognition/        ← EXP-001
│       ├── projection-lies-and-rebuild-tests/
│       └── tuple-chemistry/
│
├── External Layer (external)
│   └── LogLine-Foundation/
│       ├── canon/                               ← logline.receipt.v0 (molde canônico)
│       └── conformance/                         ← schemas, vectors, fixtures, verifiers
│
├── Migrations Layer (migrations)
│   ├── README.md                                ← regras de execução
│   └── 2026-06-21_drop_legacy_lab_log.sql       ← drop da tabela legada lab_log
│
├── Archive Layer (_archive)
│   ├── 09_STARTER_PROCESS_LEGACY.md             ← rascunho legado
│   ├── 11_VISION_SOURCE_EXPORT.md                 ← export bruto de conversa
│   └── actgraph-era/
│       └── 08_Pesquisa sobre MongoDB.md         ← leitura histórica de repo/PDF
│
└── Professional Corpus Layer (CORPUS)
    ├── README.md
    ├── AGENTS.md
    ├── DECISION_MEMO.md
    ├── ECOSYSTEM.md
    ├── LAB_PACK.md
    ├── SOURCE_REGISTRY.md
    ├── VALIDATION_REPORT_PROFESSIONAL_V3.md
    ├── .agents/skills/                          ← 8 skills
    ├── .devin/                                  ← rules, instructions, blueprints
    ├── audit/
    ├── configs/
    ├── contracts/                               ← 13 candidate.act.json
    ├── devin/
    │   ├── blueprints/
    │   ├── playbooks/
    │   └── schedules/
    ├── docs/                                    ← docs profissionais
    │   ├── data-model/
    │   ├── devin/
    │   ├── observability/
    │   ├── professionalization/
    │   ├── quality/
    │   └── security/
    ├── externalization/
    ├── manifest/
    ├── mcp/
    ├── packs/santo-andre-lab/
    │   └── vectors/                             ← valid/invalid/ambiguous
    ├── research/                                ← mirror de 10_research
    ├── run_folder_standard/
    ├── schedules/
    ├── scorecards/
    ├── templates/
    └── tools/
```

## Regras de estrutura

1. **Números são ordem, não versão.** `00`, `01`, `02`... indicam sequência de leitura, não release.
2. **Processos vivem em `09_processes/lab/`.** Tudo que é contrato ativável está ali.
3. **Pesquisa vive em `10_research/`.** Frentes, milestones, ações curtas. `CORPUS/research/` é mirror.
4. **CORPUS é o pacote exportável.** Skills, playbooks, templates, vectors — tudo que um agente ou Devin consome.
5. **Composição é por hash, não por mutação.** Documentado em `CONTENT_ADDRESSABLE_COMPOSITION.md`.
6. **`09_processes/lab` é a doutrina operacional atual.** Todo contrato, estado e regra de ativação vive ali. CORPUS e documentos raiz antigos devem ser interpretados por essa camada, salvo marcação explícita de legado.
7. **CORPUS é biblioteca profissional, não centro.** Interpretação atual flui dos docs raiz + `09_processes/lab`.
8. **`external/` é dependência normativa espelhada.** Repositórios externos (canon, conformance) clonados como leitura offline. Não editar diretamente; atualizar via reclone.
9. **`_archive/` é legado e contexto histórico.** Documentos ActGraph-era, exports brutos, e rascunhos supercedidos. Não são doutrina operacional.
10. **O ledger único é `public.logline_acts` no Supabase project `ipfbjwhnhgbxoynqmfxz`.** A `lab` CLI é o único caminho de I/O. Toda memória do Lab deve ser consultada e registrada lá como `logline.receipt.v0`. A tabela legada `lab_log` foi descontinuada e será removida.
