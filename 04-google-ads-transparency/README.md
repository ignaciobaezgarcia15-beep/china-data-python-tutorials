# 用 Python 查看竞争对手在谷歌投放的所有广告（谷歌广告透明度中心）

做出海营销时，最直接的竞品研究就是看对手在谷歌投了什么广告。谷歌广告透明度中心是公开的，本文用 Python 按域名获取对手的广告：格式、首次投放时间、投放天数和投放国家。示例：nike.com。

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

ads = run("neronbaez/google-ads-transparency-scraper", {"queries": ["nike.com"], "maxAdsPerQuery": 10})
for ad in sorted(ads, key=lambda a: a.get("daysShown") or 0, reverse=True)[:5]:
    print(f'{ad["advertiserName"][:22]:<22} | {ad["format"]:<5} | 首次投放 {ad["firstShown"][:10]} | 投放 {ad["daysShown"]} 天 | {len(ad.get("regions") or [])} 个国家')
```

## 真实运行结果（2026 年 12 月 20 日）

```text
Nike Retail BV         | TEXT  | 首次投放 2021-10-25 | 投放 1843 天 | 44 个国家
Nike Retail BV         | IMAGE | 首次投放 2021-10-25 | 投放 1829 天 | 1 个国家
Nike Retail BV         | IMAGE | 首次投放 2021-10-25 | 投放 1829 天 | 1 个国家
Nike Retail BV         | IMAGE | 首次投放 2021-10-25 | 投放 1829 天 | 1 个国家
Nike, Inc.             | TEXT  | 首次投放 2022-11-30 | 投放 1421 天 | 1 个国家
```

## 进阶用法

投放天数越长的广告，通常是效果最好的广告，值得重点研究它的文案和落地页。

## 价格

每条广告 0.0015–0.0025 美元，10 条带详情的广告约 0.025 美元。 不写代码也可以直接在网页上运行并导出 Excel/CSV：[https://apify.com/neronbaez/google-ads-transparency-scraper](https://apify.com/neronbaez/google-ads-transparency-scraper)

如果你需要新的字段或功能，欢迎在 Actor 页面的 Issues 里留言。

运行：`python main.py`（示例输出见 `output_example.txt`）
