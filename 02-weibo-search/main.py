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
