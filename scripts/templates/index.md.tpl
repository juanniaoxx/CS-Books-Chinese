---
title: 书架
hide:
  - navigation
  - toc
---

<div class="shelf-hero">
  <div class="cover-mark">中 文 译 注 · 计 算 机 书 库</div>
  <h1>{{ shelf.site.hero_title }}<span class="hero-dot"> · </span><span class="hero-sub">{{ shelf.site.hero_sub }}</span></h1>
  <div class="cover-en">{{ shelf.site.en }}</div>
  <div class="cover-rule"></div>
  <p class="shelf-lead">{{ shelf.site.description }}</p>
  <div class="cover-stats">
    <span><b>{{ shelf.totals.books }}</b> 本书</span>
    <span><b>{{ shelf.totals.chapters }}</b> 章</span>
    <span><b>{{ shelf.totals.words }}</b> 万字</span>
    <span><b>{{ shelf.totals.figures }}</b> 幅插图</span>
  </div>
</div>

<div class="shelf-tools">
  <div class="shelf-filters" role="group" aria-label="按主题筛选">
    <button type="button" class="shelf-chip is-on" data-filter="all">全部<i>{{ shelf.totals.books }}</i></button>
    {% for category in shelf.categories %}
    <button type="button" class="shelf-chip" data-filter="{{ category.id }}">{{ category.zh }}<i>{{ category.count }}</i></button>
    {% endfor %}
  </div>
  <label class="shelf-search">
    <span class="shelf-search-icon" aria-hidden="true"></span>
    <input id="shelf-search" type="search" placeholder="搜索书名、作者、主题…" autocomplete="off" aria-label="搜索书目">
  </label>
</div>

<p class="shelf-empty" id="shelf-empty" hidden>没有找到匹配的书。换一个关键词，或选择「全部」。</p>

{% for category in shelf.categories %}
<section class="shelf-section" data-cat="{{ category.id }}">
  <div class="shelf-section-head">
    <h2>{{ category.zh }}</h2>
    <span>{{ category.en }}</span>
  </div>
  <div class="book-grid">
    {% for book in category.books %}
    <article class="book-card" data-cat="{{ category.id }}" data-search="{{ book.search|esc }}">
      <div class="book-card-top">
        <span class="book-card-no">{{ book.no }}</span>
        <span class="book-card-abbr">{{ book.abbr }}</span>
      </div>
      <h3 class="book-card-title"><a href="{{ book.page_base }}" target="_blank" rel="noopener">{{ book.title }}</a></h3>
      <div class="book-card-en">{{ book.en }}</div>
      <div class="book-card-by">{{ book.authors }}</div>
      <p class="book-card-desc">{{ book.tagline }}</p>
      <div class="book-card-stats">
        {% if book.stats.get('items') %}<span><b>{{ book.stats.get('items') }}</b> 条款</span>{% endif %}{% if book.stats.get('chapters') and not book.stats.get('items') %}<span><b>{{ book.stats.get('chapters') }}</b> 章</span>{% endif %}{% if book.stats.get('appendices') %}<span><b>{{ book.stats.get('appendices') }}</b> 附录</span>{% endif %}{% if book.stats.get('questions') %}<span><b>{{ book.stats.get('questions') }}</b> 道题</span>{% endif %}<span><b>{{ book.stats.get('words') }}</b> 万字</span>{% if book.stats.get('figures') %}<span><b>{{ book.stats.get('figures') }}</b> 幅图</span>{% endif %}
      </div>
      <div class="book-card-actions">
        <a class="shelf-btn primary" href="{{ book.page_base }}" target="_blank" rel="noopener">开始阅读</a>
        <a class="shelf-btn" href="{{ book.contents_url }}" target="_blank" rel="noopener">目录</a>
        <a class="shelf-btn" href="{{ book.repo }}" target="_blank" rel="noopener">GitHub</a>
      </div>
    </article>
    {% endfor %}
  </div>
</section>
{% endfor %}

<section class="shelf-routes">
  <div class="shelf-section-head">
    <h2>{{ shelf.routes|length }} 条阅读路线</h2>
    <span>Reading Paths</span>
  </div>
  <div class="route-grid">
    {% for route in shelf.routes %}
    <div class="route-card">
      <div class="route-name">{{ route.name }}</div>
      <div class="route-chain">
        {% for book in route.books %}<a href="{{ book.page_base }}" target="_blank" rel="noopener" title="{{ book.title }}">{{ book.abbr }}</a>{% if not loop.last %}<span>→</span>{% endif %}{% endfor %}
      </div>
      <p>{{ route.desc }}</p>
    </div>
    {% endfor %}
  </div>
</section>

<div class="shelf-foot">
  <p>所有站点共用一套排版：全文检索、浅色/深色模式、字号调节、插图放大与代码复制。</p>
  <p>译文仅供学习交流，原书版权归原作者与出版方所有。</p>
</div>
