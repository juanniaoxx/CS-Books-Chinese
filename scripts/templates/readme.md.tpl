# {{ book.title }}

**{{ book.en }}**

中文译注 · {{ book.authors }} · {{ book.publisher }} · {{ book.edition }}

[书库首页]({{ shelf.site.url }}) · [开始阅读]({{ book.page_base }}) · [完整目录]({{ book.page_base }}contents/) · [术语表]({{ book.page_base }}glossary/) · [GitHub 源码]({{ book.repo }})

> {{ book.tagline }}

## 导读

{% for paragraph in book.intro %}
{{ paragraph }}

{% endfor %}
**适合读者**：{{ book.audience }}

**阅读建议**

{% for item in book.reading %}
- {{ item }}
{% endfor %}

## 内容概览

{{ book.extent }}

| 卷 | 主题 | 范围 | 篇数 |
| --- | --- | --- | --- |
{% for volume in book.volumes %}
| {{ volume.label }} | {{ volume.zh }} | {{ volume.span }} | {{ volume.count }} |
{% endfor %}

{% if book.chapter_count %}
<details>
<summary>展开完整章目（{{ book.chapter_count }} 篇）</summary>

{% if book.chapter_note %}
{{ book.chapter_note }}

{% endif %}
{% for group in book.structure %}
{% if book.structure|length > 1 %}
**{{ group.label }}{% if group.zh and group.zh not in group.label %}　{{ group.zh }}{% endif %}**

{% endif %}
{% for chapter in group.chapters %}
- {{ chapter.label }}　{{ chapter.zh }}
{% endfor %}

{% endfor %}
</details>
{% endif %}

## 译本特色

{% for feature in book.features %}
- {{ feature }}
{% endfor %}
- 术语首次出现写作「中文（English）」，书末[术语表]({{ book.page_base }}glossary/)收录 {{ book.stats['terms'] }} 条。
- 全文可检索，支持浅色/深色模式、字号调节与阅读进度；{% if book.stats.get('figures') %}插图可点击放大；{% endif %}代码块可一键复制。

## 书库导航

同一书架上的全部书目：

| 分类 | 书目 |
| --- | --- |
{% for category in shelf.categories %}
| {{ category.zh }} | {% for item in category.books %}{% if item.id == book.id %}**{{ item.title }}**{% else %}[{{ item.title }}]({{ item.page_base }}){% endif %}{% if not loop.last %} · {% endif %}{% endfor %} |
{% endfor %}

## 版权说明

本书译文仅供学习交流。原书版权归 {{ book.authors }} 与 {{ book.publisher }} 所有，请勿用于商业用途。
