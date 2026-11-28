# 放映站点双语问答资料

本资料包使用合成记录。包内的名称、编号、判定规则和回执只用于本地资料交流。原件文字以 UTF-8 保存，中文与其他语言内容可在同一资料包出现。

`materials/inbox.json` 是版本 1 的来件包。每条记录含包内唯一 `id`、资料种类 `kind`、提供方或业务归档范围 `namespace`、接收顺序 `received_order`、标题 `title`、正文 `text` 和原件提供的包内引用 `references`。接收顺序可以不同于正文载明的业务时间。包内编号和引用用于定位来件。正文里的同号对象与别名仍按各自来源区分。正文包含来件方原话及其陈述的业务时间和条件，换行是原文内容的一部分。

东站、西站和景点管理方各自供稿。节目页、场馆确认、英译、勘误和站务批准保留各自原文。网页问答来件有成对提问和收到的对话文字，原件注明浏览器收到的轮号、所属站点和当时给观众看的问题。站点可从 r01、r06 分别查看节目资料。

运行环境为 Python 3.11.2，使用标准库。运行以下命令可以浏览资料索引、查看原文和核对资料引用。

```bash
python3 inspect_inputs.py materials/inbox.json
python3 inspect_inputs.py materials/inbox.json --record r10
python3 -m unittest discover -s tests -v
```
