import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])  # 在 Apify 控制台 Settings → API & Integrations 复制 token


def run(actor, run_input):
    r = client.actor(actor).call(run_input=run_input, logger=None)
    return list(client.dataset(r.default_dataset_id).iterate_items())

ads = run("neronbaez/google-ads-transparency-scraper", {"queries": ["nike.com"], "maxAdsPerQuery": 10})
for ad in sorted(ads, key=lambda a: a.get("daysShown") or 0, reverse=True)[:5]:
    print(f'{ad["advertiserName"][:22]:<22} | {ad["format"]:<5} | 首次投放 {ad["firstShown"][:10]} | 投放 {ad["daysShown"]} 天 | {len(ad.get("regions") or [])} 个国家')
