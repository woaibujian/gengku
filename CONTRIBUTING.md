# Contributing

欢迎提交新梗线索、补充来源、修正定义、更新状态。

这个仓库的核心目标不是“收得多”，而是“收得准、收得新、能继续被创作使用”。

## 可以贡献什么

- 新梗条目
- 旧条目的新增证据
- 梗的别名、来源、演化路径
- 风险标签修正
- 值得长期盯的账号和栏目

## 不建议提交什么

- 没有来源链接的纯主观判断
- 只在单个小圈层里出现过一次、没有扩散迹象的内容
- 大段复制视频文案、评论、专栏原文
- 直接上传受版权保护的截图、视频、音频素材

## 新线索提交标准

提交一个新梗线索时，请尽量满足以下标准：

1. 至少提供 2 个来源链接。
2. 最好同时有“原始扩散来源”和“二次解释/整理来源”。
3. 给出一句话摘要，说明它为什么火。
4. 说明它适合被怎么写、怎么借题发挥。
5. 标注明显风险，比如争议、低俗、政治敏感、侵权风险。

## 提交入口

### 普通用户

推荐直接使用 Issue 表单：

- [.github/ISSUE_TEMPLATE/candidate.yml](.github/ISSUE_TEMPLATE/candidate.yml)

### 维护者和核心贡献者

#### `candidate`

放到：

```text
data/candidates/YYYY/YYYY-MM/
```

#### `entry`

放到：

```text
data/memes/YYYY/YYYY-MM/
```

文件名建议：

```text
<slug>.yaml
```

例如：

```text
data/candidates/2026/2026-04/some-candidate-slug.yaml
data/memes/2026/2026-04/some-entry-slug.yaml
```

### 可选 watchlist

放到：

```text
data/watchlists/
```

## slug 命名建议

- 使用小写英文和连字符
- 尽量稳定，不要随热度频繁改名
- 以最主流、最可检索的叫法为准

示例：

```text
socrates-vs-skeleton
egg-cake-shop
top-rich-bear-run
```

## 条目写法建议

### `summary`

- 用一句话让第一次看到的人也能看懂
- 不要写成圈内黑话堆叠

### `usage_patterns`

- 关注这个梗通常在什么语境被用
- 说明是嘲讽、夸张、反讽、二创模板还是配音梗

### `creative_hooks`

- 写“能怎么写文章”，不要只写“这个梗很好笑”
- 最好给 2 到 5 个选题角度

### `risk_flags`

- 不是为了保守，而是为了后续 skill 能自动避坑

## 推荐工作流

1. 普通用户先提 Issue
2. 维护者按需要整理成 [templates/candidate.yaml](templates/candidate.yaml)
3. 值得长期保存的候选再整理成 [templates/entry.yaml](templates/entry.yaml)
4. 参考 [examples/candidate.example.yaml](examples/candidate.example.yaml) 和 [examples/entry.example.yaml](examples/entry.example.yaml)
5. 按 [docs/editorial-policy.md](docs/editorial-policy.md) 自查
6. 提交 PR

## Pull Request 要写什么

请在 PR 描述里明确说明：

- 这是新 `candidate`、新 `entry`，还是补充旧条目
- 你观察到的最早时间点
- 你引用了哪些来源
- 你为什么认为它值得入库
- 是否存在争议或判断不确定的地方

## 审核优先级

维护者建议按这个顺序审：

1. 来源是否可信
2. 这个梗是否真的发生了扩散
3. 摘要是否能让圈外人读懂
4. 创作角度是否有用
5. 风险标注是否足够

## 版权与合规

- 默认只存链接、摘要、结构化说明
- 不要把整段文案、整张截图、整段视频直接搬进仓库
- 如有必要，使用简短说明并保留原链接

## 给维护者的建议

如果社区开始活跃，建议尽快补：

- 自动 schema 校验
- 重复条目检测
- “最近 7 天新增梗”索引页
- “已过气 / 已失效”状态管理
