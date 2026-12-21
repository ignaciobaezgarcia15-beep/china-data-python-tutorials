# 用 Python 实时获取抖音热榜（抖音热搜）数据

抖音热榜变化很快，手动看很难做数据分析。本文用不到 20 行 Python 代码，把抖音热搜前 50 名（排名、热度值、相关视频数、事件时间）拿下来，可以定时运行做趋势分析。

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

items = run("neronbaez/douyin-hot-search-scraper", {"maxItemsPerPlatform": 10})
for t in items:
    print(f'{t["rank"]:>2}. {t["title"]}  热度 {t["heat"]:,}  相关视频 {t.get("videoCount")}')
```

## 真实运行结果（2026 年 12 月 20 日）

```text
1. 跨年烟花去哪看  热度 12,424,089  相关视频 5
 2. 冬至就爱这一口糯叽叽  热度 12,395,778  相关视频 3
 3. 六张网培育经济新动能  热度 11,693,044  相关视频 1
 4. 沙超杯利雅得胜利vs拉斯永恒  热度 11,267,015  相关视频 5
 5. 考研数学结束  热度 10,550,795  相关视频 11
 6. 不小心拍出了人生街拍  热度 10,500,940  相关视频 10
 7. 这届网友开始自己手搓春晚短片  热度 9,316,567  相关视频 3
 8. 全网沦陷雪中悍刀行  热度 9,258,588  相关视频 3
 9. 江寻千学习竹海飞人  热度 9,256,525  相关视频 3
10. 湖远行挑战南极大陆骑行探险  热度 9,241,102  相关视频 3
```

## 进阶用法

每隔一小时运行一次（Apify 的 Schedules 功能），把结果存进表格，就能看到一个话题从上榜到下榜的完整曲线。

## 价格

每 1000 条 1.80 美元，一次完整运行（约 50 条）约 0.09 美元。 不写代码也可以直接在网页上运行并导出 Excel/CSV：[https://apify.com/neronbaez/douyin-hot-search-scraper](https://apify.com/neronbaez/douyin-hot-search-scraper)

如果你需要新的字段或功能，欢迎在 Actor 页面的 Issues 里留言。

运行：`python main.py`（示例输出见 `output_example.txt`）
