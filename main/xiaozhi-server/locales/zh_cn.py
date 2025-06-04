# main/xiaozhi-server/locales/zh_cn.py
translations = {
    "HELLO_WORLD": "你好，世界",
    "WEATHER_SUNNY": "晴",
    "WEATHER_CLOUDY": "多云",
    "WEATHER_LOCATION_NOT_FOUND": "未找到相关的城市: {location}，请确认地点是否正确",
    "WEATHER_REQUEST_FAILED": "天气请求失败",
    "NEWS_FETCH_ERROR": "抱歉，获取新闻时发生错误，请稍后再试。",
    "SERVER_SECRET_VALIDATION_FAILED": "服务器密钥验证失败",
    "CANNOT_GET_SERVER_INSTANCE": "无法获取服务器实例",
    "CONFIG_UPDATE_FAILED_ERROR": "更新配置失败: {error}",
    "CONFIG_UPDATE_FAILED": "更新服务器配置失败",
    "CONFIG_UPDATE_SUCCESS": "配置更新成功",
    "WAKEUP_GREETING": "嘿，你好呀",
    "TIME_CURRENT_DATE_TIME": "当前日期: {current_date}，当前时间: {current_time}， {current_weekday}",
    "LUNAR_INFO_PROMPT": "根据以下信息回应用户的查询请求，并提供与{query}相关的信息：\n",
    "LUNAR_INFO_DETAILS": (
        "当前公历日期: {current_date}，当前时间: {current_time}，{current_weekday}\n"
        "农历信息：\n"
        "{lunarYearCn}年{lunarMonthCn}{lunarDayCn}\n"
        "干支: {year8Char}年 {month8Char}月 {day8Char}日\n"
        "生肖: 属{chineseYearZodiac}\n"
        "八字: {full8Char}\n"
        "今日节日: {holidays}\n"
        "今日节气: {todaySolarTerms}\n"
        "下一节气: {nextSolarTerm} {nextSolarTermYear}年{nextSolarTermDate_month}月{nextSolarTermDate_day}日\n"
        "今年节气表: {thisYearSolarTermsDic}\n"
        "生肖冲煞: {chineseZodiacClash}\n"
        "星座: {starZodiac}\n"
        "纳音: {nayin}\n"
        "彭祖百忌: {pengTaboo}\n"
        "值日: {today12DayOfficer_officer}执位\n"
        "值神: {today12DayOfficer_god}({today12DayOfficer_luck})\n"
        "廿八宿: {the28Stars}\n"
        "吉神方位: {luckyGodsDirection}\n"
        "今日胎神: {fetalGod}\n"
        "宜: {goodThings}\n"
        "忌: {badThings}\n"
        "(默认返回干支年和农历日期；仅在要求查询宜忌信息时才返回本日宜忌)"
    ),
    "DEFAULT_LUNAR_QUERY": "默认查询干支年和农历日期",
    "MONDAY": "星期一",
    "TUESDAY": "星期二",
    "WEDNESDAY": "星期三",
    "THURSDAY": "星期四",
    "FRIDAY": "星期五",
    "SATURDAY": "星期六",
    "SUNDAY": "星期日",

    # Keys for get_weather.py
    "WEATHER_REPORT_INTRO": "您查询的位置是：{city_name}\n\n当前天气: {current_abstract}\n",
    "WEATHER_REPORT_DETAILS_HEADER": "详细参数：\n",
    "WEATHER_REPORT_PARAM_ITEM": "  · {key}: {value}\n",
    "WEATHER_REPORT_FORECAST_HEADER": "\n未来7天预报：\n",
    "WEATHER_REPORT_FORECAST_ITEM": "{date}: {weather}，气温 {low_temp}~{high_temp}\n",
    "WEATHER_REPORT_PROMPT_SPECIFIC_DAY": "\n（如需某一天的具体天气，请告诉我日期）",
    "WEATHER_CONDITION_UNKNOWN": "未知",
    "WEATHER_CODES": {
        "100": "晴", "101": "多云", "102": "少云", "103": "晴间多云", "104": "阴",
        "150": "晴", "151": "多云", "152": "少云", "153": "晴间多云", # "150": "夜晴" but API might not distinguish well
        "300": "阵雨", "301": "强阵雨", "302": "雷阵雨", "303": "强雷阵雨",
        "304": "雷阵雨伴有冰雹", "305": "小雨", "306": "中雨", "307": "大雨",
        "308": "极端降雨", "309": "毛毛雨/细雨", "310": "暴雨", "311": "大暴雨",
        "312": "特大暴雨", "313": "冻雨", "314": "小到中雨", "315": "中到大雨",
        "316": "大到暴雨", "317": "暴雨到大暴雨", "318": "大暴雨到特大暴雨",
        "350": "阵雨", "351": "强阵雨", "399": "雨",
        "400": "小雪", "401": "中雪", "402": "大雪", "403": "暴雪", "404": "雨夹雪",
        "405": "雨雪天气", "406": "阵雨夹雪", "407": "阵雪", "408": "小到中雪",
        "409": "中到大雪", "410": "大到暴雪", "456": "阵雨夹雪", "457": "阵雪", "499": "雪",
        "500": "薄雾", "501": "雾", "502": "霾", "503": "扬沙", "504": "浮尘",
        "507": "沙尘暴", "508": "强沙尘暴", "509": "浓雾", "510": "强浓雾",
        "511": "中度霾", "512": "重度霾", "513": "严重霾", "514": "大雾",
        "515": "特强浓雾",
        "900": "热", "901": "冷", "999": "未知"
    },

    # Keys for get_news_from_chinanews.py
    "NEWS_NO_TITLE": "无标题",
    "NEWS_NO_DESCRIPTION": "无描述",
    "NEWS_UNKNOWN_TIME": "未知时间",
    "NEWS_RSS_FETCH_ERROR": "获取RSS新闻失败: {error}",
    "NEWS_DETAIL_FETCH_ERROR": "无法获取详细内容",
    "NEWS_NO_RECENT_NEWS": "抱歉，没有找到最近查询的新闻，请先获取一条新闻。",
    "NEWS_NO_LINK_FOR_DETAIL": "抱歉，该新闻没有可用的链接获取详细内容。",
    "NEWS_DETAIL_FETCH_FAILED": "抱歉，无法获取《{title}》的详细内容，可能是链接已失效或网站结构发生变化。",
    "NEWS_DETAIL_REPORT_PROMPT": (
        "根据下列数据，用{lang}回应用户的新闻详情查询请求：\n\n"
        "新闻标题: {title}\n"
        "详细内容: {detail_content}\n\n"
        "(请对上述新闻内容进行总结，提取关键信息，以自然、流畅的方式向用户播报，"
        "不要提及这是总结，就像是在讲述一个完整的新闻故事)"
    ),
    "NEWS_LIST_FETCH_FAILED": "抱歉，未能获取到新闻信息，请稍后再试。",
    "NEWS_LIST_REPORT_PROMPT": (
        "根据下列数据，用{lang}回应用户的新闻查询请求：\n\n"
        "新闻标题: {title}\n"
        "发布时间: {pubDate}\n"
        "新闻内容: {description}\n\n"
        "(请以自然、流畅的方式向用户播报这条新闻，可以适当总结内容，"
        "直接读出新闻即可，不需要额外多余的内容。"
        "如果用户询问更多详情，告知用户可以说'请详细介绍这条新闻'获取更多内容)"
    ),
    "NEWS_CATEGORY_SOCIETY": "社会",
    "NEWS_CATEGORY_WORLD": "国际",
    "NEWS_CATEGORY_FINANCE": "财经",
    "NEWS_CATEGORY_MAP_SOCIETY": "society",
    "NEWS_CATEGORY_MAP_WORLD": "world",
    "NEWS_CATEGORY_MAP_FINANCE": "finance",
}
