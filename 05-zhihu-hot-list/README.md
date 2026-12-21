# 用 Python 获取知乎热榜，找到“热度高、回答少”的问题

知乎热榜反映的是大家正在讨论的话题。本文用 Python 获取知乎热榜（标题、热度、回答数、摘要），再计算“热度/回答数”，找出热度高但回答少、最值得去回答的问题。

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

qs = run("neronbaez/zhihu-hot-list-scraper", {"maxItemsPerPlatform": 10})
for q in qs:
    ratio = q["heat"] / max(q.get("answers") or 1, 1)
    print(f'{q["rank"]:>2}. {q["title"][:36]}  {q["heatText"]}  {q.get("answers")} 个回答  (热度/回答 {ratio:,.0f})')
```

## 真实运行结果（2026 年 12 月 20 日）

```text
1. 哈尔滨病猪事件 60 人被采取刑事强制措施，后续将如何调查？涉事者面临哪  3941 万热度  514 个回答  (热度/回答 76,673)
 2. 如何看待 Blacklight 对中国工程院院士、清华信息科学技术学院院  2781 万热度  271 个回答  (热度/回答 102,620)
 3. DeepSeek 3FS 出来了，大伙咋评价？  851 万热度  209 个回答  (热度/回答 40,718)
 4. 现在怎么没有C919的消息了？  396 万热度  51 个回答  (热度/回答 77,647)
 5. 郭帆透露《流浪地球 3》还在赶工，此前发布的为正片片段，最晚上映前 11  272 万热度  48 个回答  (热度/回答 56,667)
 6. 日本上空出现大量乌鸦，网友惊叹宛如末日，可能是受前几日北海道地震影响吗？  194 万热度  59 个回答  (热度/回答 32,881)
 7. 如何评价智谱预计将在12月推出约3万亿参数的GLM-5.5？  184 万热度  41 个回答  (热度/回答 44,878)
 8. 如果太阳熄灭 1 秒钟的话，地球上会在8分20秒后黑一秒钟吗？  169 万热度  45 个回答  (热度/回答 37,556)
 9. 如何评价托比版蜘蛛侠在《复仇者联盟5》中的谢幕？是否有复活的可能？  162 万热度  26 个回答  (热度/回答 62,308)
10. 高校要求学生直播带货到晚 10 点，这种「教学改革」真能学到知识吗？会带  146 万热度  44 个回答  (热度/回答 33,182)
```

## 进阶用法

每天定时运行，把“热度/回答”最高的问题推送到自己的群里，适合做内容运营和选题。

## 价格

每 1000 条 1.80 美元，一次完整运行（30 条）约 0.05 美元。 不写代码也可以直接在网页上运行并导出 Excel/CSV：[https://apify.com/neronbaez/zhihu-hot-list-scraper](https://apify.com/neronbaez/zhihu-hot-list-scraper)

如果你需要新的字段或功能，欢迎在 Actor 页面的 Issues 里留言。

运行：`python main.py`（示例输出见 `output_example.txt`）
