import random
import requests
import random
import requests
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
from config.logger import setup_logging
from plugins_func.register import register_function, ToolType, ActionResponse, Action
from core.i18n import get_text

TAG = __name__
logger = setup_logging()

GET_NEWS_FROM_CHINANEWS_FUNCTION_DESC = {
    "type": "function",
    "function": {
        "name": "get_news_from_chinanews",
        "description": (
            "获取最新新闻，随机选择一条新闻进行播报。"
            "用户可以指定新闻类型，如社会新闻、科技新闻、国际新闻等。"
            "如果没有指定，默认播报社会新闻。"
            "用户可以要求获取详细内容，此时会获取新闻的详细内容。"
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "description": "新闻类别，例如社会、科技、国际。可选参数，如果不提供则使用默认类别",
                },
                "detail": {
                    "type": "boolean",
                    "description": "是否获取详细内容，默认为false。如果为true，则获取上一条新闻的详细内容",
                },
                "lang": {
                    "type": "string",
                    "description": "返回用户使用的语言code，例如zh_CN/zh_HK/en_US/ja_JP等，默认zh_CN",
                },
            },
            "required": ["lang"],
        },
    },
}


def fetch_news_from_rss(rss_url):
    """从RSS源获取新闻列表"""
    try:
        response = requests.get(rss_url)
        response.raise_for_status()

        # 解析XML
        root = ET.fromstring(response.content)

        # 查找所有item元素（新闻条目）
        news_items = []
        for item in root.findall(".//item"):
            title = (
                item.find("title").text if item.find("title") is not None else get_text("NEWS_NO_TITLE")
            )
            link = item.find("link").text if item.find("link") is not None else "#"
            description = (
                item.find("description").text
                if item.find("description") is not None
                else get_text("NEWS_NO_DESCRIPTION")
            )
            pubDate = (
                item.find("pubDate").text
                if item.find("pubDate") is not None
                else get_text("NEWS_UNKNOWN_TIME")
            )

            news_items.append(
                {
                    "title": title,
                    "link": link,
                    "description": description,
                    "pubDate": pubDate,
                }
            )

        return news_items
    except Exception as e:
        logger.bind(tag=TAG).error(get_text("NEWS_RSS_FETCH_ERROR", error=e))
        return []


def fetch_news_detail(url):
    """获取新闻详情页内容并总结"""
    try:
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.content, "html.parser")

        # 尝试提取正文内容 (这里的选择器需要根据实际网站结构调整)
        content_div = soup.select_one(
            ".content_desc, .content, article, .article-content"
        )
        if content_div:
            paragraphs = content_div.find_all("p")
            content = "\n".join(
                [p.get_text().strip() for p in paragraphs if p.get_text().strip()]
            )
            return content
        else:
            # 如果找不到特定的内容区域，尝试获取所有段落
            paragraphs = soup.find_all("p")
            content = "\n".join(
                [p.get_text().strip() for p in paragraphs if p.get_text().strip()]
            )
            return content[:2000]  # 限制长度
    except Exception as e:
        logger.bind(tag=TAG).error(f"获取新闻详情失败: {e}") # Internal log
        return get_text("NEWS_DETAIL_FETCH_ERROR")


def map_category(category_text):
    """将用户输入的中文类别映射到配置文件中的类别键"""
    if not category_text:
        return None # Or perhaps a default category key like get_text("NEWS_CATEGORY_MAP_SOCIETY")

    # NOTE_USER: The map_category function expects Chinese category names as input from the LLM/user.
    # If the category names are localized on the client-side or by the LLM in French,
    # this mapping logic will need to be adapted or use language-neutral keys.
    # The keys of this map are what the LLM is expected to understand/provide.
    category_map = {
        get_text("NEWS_CATEGORY_SOCIETY"): get_text("NEWS_CATEGORY_MAP_SOCIETY"),
        get_text("NEWS_CATEGORY_WORLD"): get_text("NEWS_CATEGORY_MAP_WORLD"),
        get_text("NEWS_CATEGORY_FINANCE"): get_text("NEWS_CATEGORY_MAP_FINANCE"),
        # Aliases that might come from user input
        get_text("NEWS_CATEGORY_SOCIETY") + "新闻": get_text("NEWS_CATEGORY_MAP_SOCIETY"), # "社会新闻"
        get_text("NEWS_CATEGORY_WORLD") + "新闻": get_text("NEWS_CATEGORY_MAP_WORLD"),   # "国际新闻"
        get_text("NEWS_CATEGORY_FINANCE") + "新闻": get_text("NEWS_CATEGORY_MAP_FINANCE"), # "财经新闻"
        "金融": get_text("NEWS_CATEGORY_MAP_FINANCE"), # Hardcoded alias as it's less likely to be a direct i18n key
        "经济": get_text("NEWS_CATEGORY_MAP_FINANCE"), # Hardcoded alias
    }

    # 转换为小写并去除空格 - this might be problematic if keys are case-sensitive and localized.
    # For now, assume category_text from LLM is one of the keys in category_map or their Chinese equivalent.
    # The .get method will handle cases where category_text is not directly in map.
    # If category_text is already localized (e.g. "Société"), it won't match "社会".
    # This part highlights the complexity of localizing free-text inputs for mapping.
    # A robust solution might involve the LLM returning a neutral key.

    # Prioritize direct match, then normalized match if needed, though normalization for localized keys is tricky.
    # For now, we rely on get_text() to provide the keys as they are stored in the translation files.
    return category_map.get(category_text.strip(), category_text) # Fallback to original text if no map


@register_function(
    "get_news_from_chinanews",
    GET_NEWS_FROM_CHINANEWS_FUNCTION_DESC,
    ToolType.SYSTEM_CTL,
)
def get_news_from_chinanews(
    conn, category: str = None, detail: bool = False, lang: str = "zh_CN"
):
    """获取新闻并随机选择一条进行播报，或获取上一条新闻的详细内容"""
    try:
        # 如果detail为True，获取上一条新闻的详细内容
        if detail:
            if (
                not hasattr(conn, "last_news_link")
                or not conn.last_news_link
                or "link" not in conn.last_news_link
            ):
                return ActionResponse(
                    Action.REQLLM,
                    get_text("NEWS_NO_RECENT_NEWS"),
                    None,
                )

            link = conn.last_news_link.get("link")
            title = conn.last_news_link.get("title", get_text("NEWS_NO_TITLE"))

            if link == "#":
                return ActionResponse(
                    Action.REQLLM, get_text("NEWS_NO_LINK_FOR_DETAIL"), None
                )

            logger.bind(tag=TAG).debug(f"获取新闻详情: {title}, URL={link}")

            # 获取新闻详情
            detail_content = fetch_news_detail(link)

            if not detail_content or detail_content == get_text("NEWS_DETAIL_FETCH_ERROR"):
                return ActionResponse(
                    Action.REQLLM,
                    get_text("NEWS_DETAIL_FETCH_FAILED", title=title),
                    None,
                )

            # 构建详情报告
            detail_report = get_text("NEWS_DETAIL_REPORT_PROMPT", lang=lang, title=title, detail_content=detail_content)
            return ActionResponse(Action.REQLLM, detail_report, None)

        # 否则，获取新闻列表并随机选择一条
        # 从配置中获取RSS URL
        rss_config = conn.config["plugins"]["get_news_from_chinanews"]
        default_rss_url = rss_config.get(
            "default_rss_url", "https://www.chinanews.com.cn/rss/society.xml"
        )

        # 将用户输入的类别映射到配置中的类别键
        mapped_category = map_category(category)

        # 如果提供了类别，尝试从配置中获取对应的URL
        rss_url = default_rss_url
        if mapped_category and mapped_category in rss_config.get("category_urls", {}):
            rss_url = rss_config["category_urls"][mapped_category]

        logger.bind(tag=TAG).info(
            f"获取新闻: 原始类别={category}, 映射类别={mapped_category}, URL={rss_url}"
        )

        # 获取新闻列表
        news_items = fetch_news_from_rss(rss_url)

        if not news_items:
            return ActionResponse(
                Action.REQLLM, get_text("NEWS_LIST_FETCH_FAILED"), None
            )

        # 随机选择一条新闻
        selected_news = random.choice(news_items)

        # 保存当前新闻链接到连接对象，以便后续查询详情
        if not hasattr(conn, "last_news_link"):
            conn.last_news_link = {}
        conn.last_news_link = {
            "link": selected_news.get("link", "#"),
            "title": selected_news.get("title", get_text("NEWS_NO_TITLE")),
        }

        # 构建新闻报告
        news_report = get_text("NEWS_LIST_REPORT_PROMPT", lang=lang, title=selected_news['title'], pubDate=selected_news['pubDate'], description=selected_news['description'])
        return ActionResponse(Action.REQLLM, news_report, None)

    except Exception as e:
        logger.bind(tag=TAG).error(get_text("NEWS_FETCH_ERROR", error=e)) # Using generic fetch error key
        return ActionResponse(
            Action.REQLLM, get_text("NEWS_FETCH_ERROR", error=e), None # Redundant error=e but keeps pattern
        )
