def read_site_data():
    return [
        {
            "title": "易胜博体育",
            "url": "https://cnwebs-ysb.com",
            "keywords": ["易胜博体育", "体育赛事", "在线娱乐", "竞猜"],
            "tags": ["体育", "娱乐", "赛事"],
            "description": "易胜博体育提供丰富的体育赛事资讯与娱乐服务，涵盖多种热门项目。"
        },
        {
            "title": "易胜博体育新闻",
            "url": "https://cnwebs-ysb.com/news",
            "keywords": ["体育新闻", "易胜博", "赛事动态"],
            "tags": ["新闻", "体育", "资讯"],
            "description": "实时更新体育新闻和赛事动态，让用户了解最新体育热点。"
        },
        {
            "title": "易胜博体育社区",
            "url": "https://cnwebs-ysb.com/community",
            "keywords": ["社区", "讨论", "易胜博体育"],
            "tags": ["社区", "用户交流", "体育"],
            "description": "用户社区提供互动平台，讨论赛事、分享观点与经验。"
        }
    ]


def format_summary(site):
    kw = ", ".join(site["keywords"])
    tg = ", ".join(site["tags"])
    lines = [
        f"标题: {site['title']}",
        f"URL: {site['url']}",
        f"关键词: {kw}",
        f"标签: {tg}",
        f"说明: {site['description']}",
        ""
    ]
    return "\n".join(lines)


def generate_structured_summary(sites):
    header = "站点资料结构化摘要 (共 {} 个站点)".format(len(sites))
    sep = "=" * 50
    parts = [header, sep]
    for idx, site in enumerate(sites, 1):
        parts.append(f"站点 {idx}")
        parts.append(format_summary(site))
    return "\n".join(parts)


def main():
    data = read_site_data()
    output = generate_structured_summary(data)
    print(output)


if __name__ == "__main__":
    main()