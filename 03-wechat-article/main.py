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
