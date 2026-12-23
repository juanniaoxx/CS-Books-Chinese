---
title: 总表
hide:
  - toc
---

<div class="catalog-body" markdown="1">

# 全部书目

<p class="page-lead">{{ shelf.totals.books }} 本书，按主题分为 {{ shelf.categories|length }} 组。每一行都给出在线阅读、完整目录、术语表与源码入口。</p>

{% for category in shelf.categories %}
## {{ category.zh }}

<p class="toc-vol-en">{{ category.en }} · {{ category.note }}</p>

| 书名 | 作者 | 规模 | 入口 |
| --- | --- | --- | --- |
{% for book in category.books %}
| **[{{ book.title }}]({{ book.page_base }})**<br><span class="catalog-en">{{ book.en }}</span> | {{ book.authors }} | {{ book.catalog_scale }} | [阅读]({{ book.page_base }}) · [目录]({{ book.page_base }}contents/) · [术语]({{ book.page_base }}glossary/) · [源码]({{ book.repo }}) |
{% endfor %}

{% endfor %}

<div class="shelf-foot">
  <p>共 {{ shelf.totals.books }} 本 · {{ shelf.totals.chapters }} 章 · {{ shelf.totals.words }} 万字 · {{ shelf.totals.figures }} 幅插图。</p>
  <p>译文仅供学习交流，原书版权归原作者与出版方所有。</p>
</div>
</div>
