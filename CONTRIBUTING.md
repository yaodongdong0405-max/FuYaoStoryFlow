# 一起改进 FuYaoStoryFlow

最有帮助的反馈是能看出哪句话被改坏了。可以在 [Issues](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/issues) 留下最小的虚构例子，写明使用的版本、请求、材料、实际回答和希望保留的部分。请先去掉可识别的个人信息、账号数据和未公开稿件。

For bug reports, include the version, a fictional input, your request, the actual output and what should have stayed unchanged. Avoid unpublished drafts and personal information.

## 开发检查

Skill 本身只包含文本。维护脚本使用 Python 3.11 标准库。从仓库根目录运行以下命令。

```sh
python3 -B -m unittest discover -s tools -v
python3 -B tools/package_skill.py dist
```

第一条在临时目录检查元数据、引用、文件清单、重复构建与覆盖保护。第二条输出 ZIP 和 SHA-256。已有同版本文件若内容不同，脚本会拒绝覆盖。

## 修改说明文件

1. 通用入口在 [SKILL.md](skills/fuyao-storyflow/SKILL.md)。具体模式的例子尽量放到相应参考页。
2. 需要增减参考页时，同步入口链接和 [打包清单](tools/package_skill.py)。安装包只收录明确列出的文件。
3. 用 [练习材料](evals/README.md) 对照修改前后，记录改善与代价。工程测试无法评判一段故事是否动人。
4. 改变分发内容时更新版本号和 [变更记录](CHANGELOG.md)，别替换已发布版本。
