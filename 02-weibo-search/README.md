# 用 Python 按关键词搜索微博，做品牌舆情监测

想知道大家在微博上怎么说你的品牌？本文用 Python 按关键词搜索微博（综合、实时、热门），拿到每条微博的点赞、转发、评论和作者，并按互动量排序。示例品牌：蜜雪冰城。

说明：本文用的 Actor 是我自己开发的，只读取公开数据，不需要登录，也不需要中国手机号。

## 准备（2 分钟）

1. 在 [apify.com](https://apify.com) 注册免费账号（免费额度足够跑完本文）。
2. 在控制台 **Settings → API & Integrations** 复制 API token。
3. 安装客户端并设置环境变量：

```bash
pip install "apify-client>=3"
export APIFY_TOKEN="你的token"
```

## 代码

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])  # 在 Apify 控制台 Settings → API & Integrations 复制 token


def run(actor, run_input):
    r = client.actor(actor).call(run_input=run_input, logger=None)
    return list(client.dataset(r.default_dataset_id).iterate_items())

posts = run("neronbaez/weibo-search-scraper", {"searchQueries": ["蜜雪冰城"], "maxPostsPerQuery": 10})
for p in sorted(posts, key=lambda p: p.get("likes") or 0, reverse=True)[:5]:
    text = p["text"].replace("\n", " ")[:40]
    print(f'赞 {p["likes"]:>5} | 转发 {p["reposts"]:>4} | 评论 {p["comments"]:>4} | {p["userName"]}: {text}')
```

## 真实运行结果（2026 年 12 月 20 日）

```text
赞 21167 | 转发 1460 | 评论 2743 | 南派三叔: 雪王如约而至，雨村难得下雪，却可以天天吃到冰淇淋和奶茶了。这一次雪王加入了探险队
赞  1264 | 转发 3880 | 评论  974 | 蜜雪冰城: #蜜雪冰城抹茶# 新品热卖中！ 🍵千目抹茶茉莉🍵云顶芝士抹茶 千目级精研细磨，入
赞   919 | 转发 2231 | 评论  590 | 蜜雪冰城: ☃️18米雪王雪雕已解冻约35% 【转+关】12月25日抽5个「小熊雪王公仔」 
赞   604 | 转发 1541 | 评论  361 | 蜜雪冰城: 蜜雪冰城去美国一周年啦～ 雪王再次打卡时代广场大屏 【转+关】12月25日抽6个
赞   508 | 转发    2 | 评论   12 | 窝想吃一口饼干: 田作之赫  三年了中间终于不开蜜雪冰城了
```

## 进阶用法

加上品牌的别名和英文名一起搜索；定时运行，把每天的结果合并起来，就是一个简单的舆情监测。

## 价格

每 1000 条微博 3.99 美元（2027 年 1 月 4 日起，此前为 2 美元），搜索 30 条约 0.12 美元。注意：不登录时，微博每次搜索大约返回 30 条。 不写代码也可以直接在网页上运行并导出 Excel/CSV：[https://apify.com/neronbaez/weibo-search-scraper](https://apify.com/neronbaez/weibo-search-scraper)

如果你需要新的字段或功能，欢迎在 Actor 页面的 Issues 里留言。

运行：`python main.py`（示例输出见 `output_example.txt`）
