# gengku

GitHub: `https://github.com/woaibujian/gengku`

一个面向中文互联网热梗的开源仓库骨架。

目标不是做“梗图收集站”，而是做一个适合人和 AI 一起维护的、可追踪最新热梗的结构化知识库。

## 适合解决什么问题

- 想持续记录最近冒出来的新梗，而不是只收录老梗
- 想把“梗是什么”变成可检索、可引用、可继续创作的数据
- 想让社区通过 PR 共同维护，而不是靠单人手工记笔记
- 想让后续的写作 skill、选题脚本、内容工作流直接消费这些数据

## 设计原则

- 证据优先：每个条目都要求来源链接，不接受纯主观判断
- 新梗优先：先记录“正在扩散的梗”，再补充“大而全百科”
- 机器友好：条目用统一 YAML 字段，方便脚本和 skill 读取
- 社区友好：贡献路径尽量短，提交流程尽量清晰
- 版权克制：优先保存链接、摘要、解释，不直接搬运素材

## 目录结构

```text
gengku/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   └── candidate.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── validate.yml
├── data/
│   ├── candidates/
│   │   └── .gitkeep
│   ├── memes/
│   │   └── .gitkeep
│   └── watchlists/
│       ├── bilibili-accounts.yaml
│       └── douyin-accounts.yaml
├── docs/
│   ├── editorial-policy.md
│   └── maintainer-workflow.md
├── examples/
│   ├── candidate.example.yaml
│   └── entry.example.yaml
├── scripts/
│   └── validate_entries.py
├── schemas/
│   ├── candidate.schema.json
│   └── entry.schema.json
├── templates/
│   ├── candidate.yaml
│   └── entry.yaml
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── requirements-dev.txt
└── README.md
```

## 你可以怎么用

### 用作社区梗库

1. 用户先通过 Issue 提交候选梗线索
2. 维护者整理成 `candidate`
3. 值得长期保存的内容再升格为 `entry`

### 用作内容创作底座

- 从 `data/candidates/` 读取最新线索
- 从 `data/memes/` 读取正式条目
- 用 `summary`、`usage_patterns`、`creative_hooks` 直接生成文章选题

### 用作 skill 的数据后端

推荐关系是：

- `repo` 保存原始事实和协作流程
- `export/index` 把 YAML 构建成机器更好读的 JSON
- `skill` 消费 index，用于检索、解释、创作和风险提示

也就是说，建议先把仓库做成 source of truth，再让 skill 关联这个仓库，而不是反过来。

## 数据结构

### `candidate`

最低只需要：

- `name`
- `submitted_by`
- `submitted_at`
- `source_urls`
- `why_it_matters`
- `status`

### `entry`

一个合格的梗条目，至少应该包含：

- `name`
- `summary`
- `status`
- `first_seen_at`
- `evidence`
- `creative_hooks`
- `risk_flags`

完整字段见：

- [schemas/candidate.schema.json](schemas/candidate.schema.json)
- [schemas/entry.schema.json](schemas/entry.schema.json)
- [templates/candidate.yaml](templates/candidate.yaml)
- [templates/entry.yaml](templates/entry.yaml)

## 推荐的首批运营动作

### 先收候选，再补正式条目

当前仓库已经放了两份种子 watchlist：

- [data/watchlists/bilibili-accounts.yaml](data/watchlists/bilibili-accounts.yaml)
- [data/watchlists/douyin-accounts.yaml](data/watchlists/douyin-accounts.yaml)

建议第一阶段只做三件事：

1. 每天补 3 到 10 个 `candidate`
2. 每周清理无效线索
3. 每周挑 5 个最值得写的候选升格为 `entry`

## 本地校验

先安装依赖：

```bash
pip install -r requirements-dev.txt
```

然后运行：

```bash
python scripts/validate_entries.py --repo .
python -m unittest discover -s tests -p "test_*.py"
```

## 维护者工作流

如果你准备真正开始维护这个仓库，先看：

- [docs/maintainer-workflow.md](docs/maintainer-workflow.md)

## 后续建议

如果你后面要继续把它产品化，我建议下一步补：

- `scripts/build_exports.py`
- `scripts/build_recent_index.py`
- 第一版 `skills/geng-writer/` 和 `SKILL.md`
