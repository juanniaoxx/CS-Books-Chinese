# 计算机书库

三十九本计算机经典教材的中文译注，收进同一架书。

**在线阅读**：<https://juanniaoxx.github.io/CS-Books-Chinese/>　·　**全部书目**：<https://juanniaoxx.github.io/CS-Books-Chinese/catalog/>

书库本身不存放正文，只做索引：每本书都有独立站点，保留封面、分卷目录、术语表与全文检索；这里按主题把它们排好，一页直达。

![计算机书库首页](preview.png)

## 收录书目

| 分类 | 书目 |
| --- | --- |
| 系统与底层 | [操作系统：三个简单部分](https://juanniaoxx-books.github.io/OSTEP_Chinese/) · [UNIX 环境高级编程](https://juanniaoxx-books.github.io/APUN-Chinese/) · [Linux/UNIX 系统编程接口](https://juanniaoxx-books.github.io/Linux-UNIX-/) · [深入理解计算机系统](https://juanniaoxx-books.github.io/CSAPP-Chinese/) · [计算机程序的构造和解释](https://juanniaoxx-books.github.io/SICP-Chinese/) |
| C++ 语言与工程 | [C++ Primer 第 5 版](https://juanniaoxx-books.github.io/C-Primer_Chinese/) · [Effective C++ 双卷中文译注](https://juanniaoxx-books.github.io/Effective-morden-C-Chinese-Version/) · [C++ 模板：完整指南](https://juanniaoxx-books.github.io/Cpp_Templates-Chinese-Version/) · [C++ 并发编程实战](https://juanniaoxx-books.github.io/C-Concurrency-in-Action-Chinese-Version/) · [STL源码剖析](https://juanniaoxx-books.github.io/STL-/) |
| Go 语言与并发 | [Go 并发编程](https://juanniaoxx-books.github.io/Concurrency-in-Go-Chinese/) · [Go 语言圣经](https://juanniaoxx-books.github.io/Go-Programming-Language-Chinese/) · [100 个 Go 错误](https://juanniaoxx-books.github.io/100-Go-Mistakes-Chinese/) · [Go 编程蓝图](https://juanniaoxx-books.github.io/Go-Programming-Blueprints-Chinese/) · [Go 语言原本](https://golang.design/under-the-hood/) · [Effective Go：地道 Go 编程指南](https://juanniaoxx-books.github.io/Effective-Go-Chinese/) |
| TypeScript 与 JavaScript | [Effective TypeScript（第 2 版）](https://juanniaoxx-books.github.io/Effective-TypeScript-Chinese/) · [TypeScript 编程](https://juanniaoxx-books.github.io/Programming-TypeScript-Chinese/) |
| 数据、网络与算法 | [数据库系统概念](https://juanniaoxx-books.github.io/CMU15445_Book/) · [数据密集型应用系统设计](https://juanniaoxx-books.github.io/DDIA-Chinese/) · [算法导论](https://juanniaoxx-books.github.io/CLRS-Chinese/) · [深入浅出 SQL](https://juanniaoxx-books.github.io/Head-First-SQL-Chinese/) · [SQL 性能详解](https://juanniaoxx-books.github.io/SQL-Performance-Explained-Chinese/) · [高性能 MySQL](https://juanniaoxx-books.github.io/High-Performance-MySQL-Chinese/) · [PostgreSQL 14 内部原理](https://juanniaoxx-books.github.io/PostgreSQL-14-Internals-Chinese/) · [TCP/IP 协议卷一](https://juanniaoxx-books.github.io/TCP-IP-Illustrated-Vol1-Chinese/) · [计算机网络：自顶向下方法](https://juanniaoxx-books.github.io/ComputerNetwork_Top_to_Down_Chinese/) · [破解编程面试：189 道编程题与解答](https://juanniaoxx-books.github.io/CTCI-Chinese-Version/) · [编程面试的要素：内行指南（C++ 版）](https://juanniaoxx-books.github.io/Elements-of-Programming-Interviews-Chinese/) |
| 工程实践 | [Google 软件工程](https://juanniaoxx-books.github.io/Google-Software-Engineering-Chinese/) · [程序员修炼之道](https://juanniaoxx-books.github.io/The-Pragmatic-Programmer-Chinese/) · [设计模式](https://juanniaoxx-books.github.io/Design-Patterns-Chinese/) |
| 数学基础 | [具体数学](https://juanniaoxx-books.github.io/Concrete-Mathematics-Chinese/) · [离散数学及其应用](https://juanniaoxx-books.github.io/Discrete-Mathematics-Chinese/) · [计算理论入门](https://juanniaoxx-books.github.io/Theory-of-Computation-Chinese/) · [信息论入门](https://juanniaoxx-books.github.io/Information-Theory-Chinese/) |
| 编译与语言 | [编译器设计](https://juanniaoxx-books.github.io/Engineering-a-Compiler-Chinese/) · [编译原理（第 2 版）](https://juanniaoxx-books.github.io/Compilers-Principles-Techniques-Tools-Chinese/) |
| Python 语言与工程 | [流畅的 Python（第 2 版）](https://juanniaoxx-books.github.io/Fluent-Python-Chinese/) |

共 705 章、约 1,046.2 万字、5,322 幅插图。

## 目录结构

```text
books.yml                 书目数据：书名、作者、链接、统计、导读文案（唯一数据源）
scripts/
  build_shelf.py          生成 docs/index.md、docs/catalog.md 与各书 README.md
  templates/              首页、总表、README 模板
docs/
  index.md                书架首页（生成）
  catalog.md              全部书目（生成）
  about.md                关于书库
  assets/                 样式、脚本、字体、图标
overrides/                Material 主题覆写（页头、404）
mkdocs.yml                站点配置
.github/workflows/        构建并发布到 GitHub Pages
```

## 本地预览

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

.venv/bin/mkdocs serve        # http://127.0.0.1:8000/CS-Books-Chinese/
```

只构建静态文件：

```bash
.venv/bin/mkdocs build --strict
```

构建产物在 `site/`。

## 维护书目

1. 在 `books.yml` 中增删或修改书目（分类、链接、统计、导读、阅读路线）。
2. 在仓库根目录重新生成页面与各书 README：

```bash
python3 scripts/build_shelf.py             # 生成书库页面 + 各书 README
python3 scripts/build_shelf.py --site-only # 只生成书库页面
```

各书的卷、章结构会从相邻项目的 `book.yml`（没有则 `docs/contents.md`）读取；只维护书库站点时可加 `--site-only`。

## 发布到 GitHub Pages

1. 新建仓库 `CS-Books-Chinese`，推送到 `main`；
2. 仓库 **Settings → Pages → Source** 选择 **GitHub Actions**；
3. 推送后 `.github/workflows/deploy.yml` 会自动执行 `mkdocs build --strict` 并发布 `site/`。

若仓库名不同，同步修改 `mkdocs.yml` 的 `site_url`、`books.yml` 的 `site.url`，以及各书 `overrides/partials/header.html` 中的「书库」链接；改完运行 `python3 scripts/build_shelf.py` 重写各书 README 中的导航链接。

## 版权

各书译文仅供学习交流，原书版权归原作者与出版方所有，请勿用于商业用途。
