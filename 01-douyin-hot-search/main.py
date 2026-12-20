import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])  # 在 Apify 控制台 Settings → API & Integrations 复制 token


def run(actor, run_input):
    r = client.actor(actor).call(run_input=run_input, logger=None)
    return list(client.dataset(r.default_dataset_id).iterate_items())

items = run("neronbaez/douyin-hot-search-scraper", {"maxItemsPerPlatform": 10})
for t in items:
    print(f'{t["rank"]:>2}. {t["title"]}  热度 {t["heat"]:,}  相关视频 {t.get("videoCount")}')
