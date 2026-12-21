# 用 Python 批量提取微信公众号文章全文（标题、作者、发布时间、正文）

做研究或者整理语料时，常常需要把公众号文章转成结构化数据。本文用 Python 把 mp.weixin.qq.com 文章链接批量转成 JSON：标题、公众号、作者、准确发布时间、正文和字数。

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

arts = run("neronbaez/wechat-article-scraper", {"articleUrls": [
    "https://mp.weixin.qq.com/s/RNKDCK2KoyeuMeEs6GUrow",
    "https://mp.weixin.qq.com/s/udU2ZICg60HbspgWTQdYpg"]})
for a in arts:
    print(f'{a["title"]}\n  公众号: {a["accountName"]} | 发布: {a["publishedAt"][:10]} | 字数: {a["wordCount"]}\n  {a["content"][:60]}…')
```

## 真实运行结果（2026 年 12 月 20 日）

```text
阿里又一个 20k+ stars 开源项目诞生，恭喜 fastjson！
  公众号: Doocs | 发布: 2019-11-29 | 字数: 732
  昨晚，阿里开源库 fastjson stars 数达到了 20k，温绍锦（花名：高铁）作为fastjson、Druid …
Apache Pulsar PMC成员翟佳：Pulsar 2021 展望与规划
  公众号: ApachePulsar | 发布: 2021-03-05 | 字数: 7296
  导读
在 2.28 TGIP-CN 直播活动上，我们邀请到 StreamNative 联合创始人兼 CTO、Apache…
```

## 进阶用法

把正文存进数据库或向量库，就可以做全文检索或者给大模型做知识库。

## 价格

每篇全文 0.00549 美元（1000 篇 5.49 美元）。目前按链接提取最稳定。 不写代码也可以直接在网页上运行并导出 Excel/CSV：[https://apify.com/neronbaez/wechat-article-scraper](https://apify.com/neronbaez/wechat-article-scraper)

如果你需要新的字段或功能，欢迎在 Actor 页面的 Issues 里留言。

运行：`python main.py`（示例输出见 `output_example.txt`）
