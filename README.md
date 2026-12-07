# Codex Harness Lite

给使用 Codex 做多轮任务的人。先用一张计划表写下交付物和验收条件，收尾时重开实际文件，再把反复出现的错误留成测试。仓库附一个完整的小例子：当表格调整列顺序，怎样发现“命令成功了，合计却错了”。

## 从零跑一次

准备 Git、Python 3.12 和一个可写的目录。以下命令在 Windows PowerShell 7 中验证。示例和知识检索只用 Python 标准库，克隆后可离线运行。

```powershell
git clone https://github.com/samsusan936602-pixel/codex-harness-lite.git
cd codex-harness-lite
python -B -m unittest discover -s examples/csv -v
python -B examples/csv/summary.py examples/csv/sample.csv totals.csv
Get-Content -Encoding utf8 totals.csv
python -B scripts/find_notes.py 列顺序
```

测试应显示 `OK`。打开生成的 `totals.csv`，应看到：

```csv
team,total
Alpha,7
Beta,3
```

样本的三列是 `team,reference,units`。Alpha 有两行，数量分别是 5 和 2；中间的 900 和 910 是编号。若程序按位置把编号当数量，会算出 1810。测试覆盖调换列顺序的输入，也检查已有文件得到保留。示例只创建新文件；再次试跑时请换一个输出文件名。

最后一行命令应列出 `knowledge/csv-columns.md`。打开这份经验可以看到错误的原因和复验入口。检索会在文件名、标题和正文中查找关键词；多个词用空格隔开，结果需包含全部词。

## 用到自己的项目

1. 将[计划模板](templates/plan.md)复制到任务目录，把“完成”写成别人能检查的一句话。例如“重新打开汇总表，两个团队的合计分别是 7 和 3”。中途暂停，留下当前提交、已通过的检查和下次要执行的命令。
2. 这个仓库自带项目级 [Codex 收尾 Skill](.agents/skills/harness-lite-closeout/SKILL.md)。在仓库里打开 Codex，可以输入「用 `$harness-lite-closeout` 核对这次 CSV 交付」。也可以直接照文件里的步骤做。迁到自己的仓库时，保留 `.agents/skills/` 下的相对目录。首次使用可先在 Codex 的技能列表里确认名称。
3. 遇到确实复现过的问题，把[经验模板](templates/lesson.md)复制成 `knowledge/` 下一个新的 Markdown 文件，写明现象、适用范围与复验方法。用你下次最可能想起的词搜一次，确认能找到它。保留知识检索时，一并复制 `scripts/find_notes.py` 和 `knowledge/`。

## 许可

本仓提供的代码、文档、模板、Skill 和合成数据按 **PolyForm Noncommercial License 1.0.0** 提供，可在许可规定的非商业范围内使用、修改和再分发。分发任何部分时，请附上许可全文或其官方链接，并保留许可方提供的 `Required Notice:` 声明。商业使用须另行获得授权。[许可全文](LICENSE) · [官方条款](https://polyformproject.org/licenses/noncommercial/1.0.0)
