# 怎样检查一次改稿

两份 JSON 共 29 道虚构练习。每题有编号、请求、材料、预期模式和核对项。覆盖短剧情、教程、合作说明、字幕与留存数据等情境。

- [基础练习](cases.json) 共 14 道，含只做校对的边界题。
- [进阶练习](edge-cases.json) 共 15 道，含局部改稿、时间关系、跨分钟字幕和不同长度的留存区间。

## 复现一题

从仓库根目录运行下面的命令，只打印 N02 的请求与材料。它不会调用模型或发送数据。

```sh
python3 - <<'PY'
import json
from pathlib import Path

data = json.loads(Path("evals/edge-cases.json").read_text(encoding="utf-8"))
case = next(c for c in data["cases"] if c["id"] == "N02")
print(case["request"], case["material"], sep="\n\n")
PY
```

将打印结果交给已加载 Skill 的助手，保留第一次答复后，再对照 `checks`。核对答案时请区分三种情况。

1. 原句、编号、时间和数值能直接复算。
2. 节奏、口吻和代价要回到原稿对读，允许原稿更好。
3. 理解、完播与传播效果仍需真实观看记录。这些练习不能证明播放效果。

练习已公开，也参与过开发。评估新版本时，请再准备没用过的材料。不要提交私人文稿、后台截图或真实账号数据。

[开发与打包](../CONTRIBUTING.md)
