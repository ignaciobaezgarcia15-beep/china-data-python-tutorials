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
