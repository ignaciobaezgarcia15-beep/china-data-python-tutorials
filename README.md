# 中国数据 Python 教程（抖音、微博、公众号、知乎、谷歌广告）

用 Python 获取中国平台的公开数据：抖音热榜、微博搜索、微信公众号文章、知乎热榜，以及谷歌广告透明度中心的竞品广告。每个教程都有**可直接运行的代码**和**真实运行结果**（2026 年 12 月）。

所有示例都通过 [Apify](https://apify.com) 上的 Actor 运行：只读取公开数据，**不需要登录**，也**不需要中国手机号**。说明：这些 Actor 是我自己开发的。

## 教程列表

| 教程 | 使用的 Actor |
|---|---|
| [用 Python 实时获取抖音热榜（抖音热搜）数据](01-douyin-hot-search/) | [neronbaez/douyin-hot-search-scraper](https://apify.com/neronbaez/douyin-hot-search-scraper) |
| [用 Python 按关键词搜索微博，做品牌舆情监测](02-weibo-search/) | [neronbaez/weibo-search-scraper](https://apify.com/neronbaez/weibo-search-scraper) |
| [用 Python 批量提取微信公众号文章全文（标题、作者、发布时间、正文）](03-wechat-article/) | [neronbaez/wechat-article-scraper](https://apify.com/neronbaez/wechat-article-scraper) |
| [用 Python 查看竞争对手在谷歌投放的所有广告（谷歌广告透明度中心）](04-google-ads-transparency/) | [neronbaez/google-ads-transparency-scraper](https://apify.com/neronbaez/google-ads-transparency-scraper) |
| [用 Python 获取知乎热榜，找到“热度高、回答少”的问题](05-zhihu-hot-list/) | [neronbaez/zhihu-hot-list-scraper](https://apify.com/neronbaez/zhihu-hot-list-scraper) |

## 快速开始

```bash
pip install -r requirements.txt
export APIFY_TOKEN="你的token"   # Apify 控制台 → Settings → API & Integrations
cd 01-douyin-hot-search && python main.py
```

Apify 免费账号的额度足够运行所有示例。每个教程的 README 里写了价格（按条计费）。

## 反馈

需要新的字段或功能？欢迎在本仓库提 Issue，或在对应 Actor 页面的 Issues 里留言。

## 许可

MIT
