from datetime import datetime
import cnlunar
from plugins_func.register import register_function, ToolType, ActionResponse, Action
from core.i18n import get_text

# 添加星期映射字典
# WEEKDAY_MAP is now handled by i18n keys like "MONDAY", "TUESDAY", etc.

get_time_function_desc = {
    "type": "function",
    "function": {
        "name": "get_time",
        "description": "获取今天日期或者当前时间信息",
        "parameters": {"type": "object", "properties": {}, "required": []},
    },
}


@register_function("get_time", get_time_function_desc, ToolType.WAIT)
def get_time():
    """
    获取当前的日期时间信息
    """
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    current_date = now.strftime("%Y-%m-%d")
    weekday_key = now.strftime("%A").upper() # e.g., "MONDAY"
    current_weekday = get_text(weekday_key)
    response_text = get_text("TIME_CURRENT_DATE_TIME", current_date=current_date, current_time=current_time, current_weekday=current_weekday)

    return ActionResponse(Action.REQLLM, response_text, None)


get_lunar_function_desc = {
    "type": "function",
    "function": {
        "name": "get_lunar",
        "description": (
            "用于获取今天的阴历/农历和黄历信息。"
            "用户可以指定查询内容，如：阴历日期、天干地支、节气、生肖、星座、八字、宜忌等。"
            "如果没有指定查询内容，则默认查询干支年和农历日期。"
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "要查询的内容，例如阴历日期、天干地支、节日、节气、生肖、星座、八字、宜忌等",
                }
            },
            "required": [],
        },
    },
}


@register_function("get_lunar", get_lunar_function_desc, ToolType.WAIT)
def get_lunar(query=None):
    """
    用于获取当前的阴历/农历，和天干地支、节气、生肖、星座、八字、宜忌等黄历信息
    """
    now = datetime.now()
    current_time = now.strftime("%H:%M:%S")
    current_date = now.strftime("%Y-%m-%d")
    weekday_key = now.strftime("%A").upper()
    current_weekday = get_text(weekday_key)

    # 如果 query 为 None，则使用默认文本
    final_query_text = query if query else get_text("DEFAULT_LUNAR_QUERY")
    response_text = get_text("LUNAR_INFO_PROMPT", query=final_query_text)

    lunar = cnlunar.Lunar(now, godType="8char")

    details_params = {
        "current_date": current_date,
        "current_time": current_time,
        "current_weekday": current_weekday,
        "lunarYearCn": lunar.lunarYearCn,
        "lunarMonthCn": lunar.lunarMonthCn[:-1] if lunar.lunarMonthCn.endswith('月') else lunar.lunarMonthCn, # Handle potential "月"
        "lunarDayCn": lunar.lunarDayCn,
        "year8Char": lunar.year8Char,
        "month8Char": lunar.month8Char,
        "day8Char": lunar.day8Char,
        "chineseYearZodiac": lunar.chineseYearZodiac,
        "full8Char": " ".join([lunar.year8Char, lunar.month8Char, lunar.day8Char, lunar.twohour8Char]),
        "holidays": ",".join(filter(None, (lunar.get_legalHolidays(), lunar.get_otherHolidays(), lunar.get_otherLunarHolidays()))),
        "todaySolarTerms": lunar.todaySolarTerms,
        "nextSolarTerm": lunar.nextSolarTerm,
        "nextSolarTermYear": lunar.nextSolarTermYear,
        "nextSolarTermDate_month": lunar.nextSolarTermDate[0],
        "nextSolarTermDate_day": lunar.nextSolarTermDate[1],
        "thisYearSolarTermsDic": ", ".join([f"{term}({date[0]}月{date[1]}日)" for term, date in lunar.thisYearSolarTermsDic.items()]),
        "chineseZodiacClash": lunar.chineseZodiacClash,
        "starZodiac": lunar.starZodiac,
        "nayin": lunar.get_nayin(),
        "pengTaboo": lunar.get_pengTaboo(delimit=", "),
        "today12DayOfficer_officer": lunar.get_today12DayOfficer()[0],
        "today12DayOfficer_god": lunar.get_today12DayOfficer()[1],
        "today12DayOfficer_luck": lunar.get_today12DayOfficer()[2],
        "the28Stars": lunar.get_the28Stars(),
        "luckyGodsDirection": " ".join(lunar.get_luckyGodsDirection()),
        "fetalGod": lunar.get_fetalGod(),
        "goodThings": "、".join(lunar.goodThing[:10]), # Assuming we always show top 10 or the key handles empty
        "badThings": "、".join(lunar.badThing[:10])   # Assuming we always show top 10 or the key handles empty
    }

    # The LUNAR_INFO_DETAILS key itself contains the logic for when to show宜/忌
    # based on the original prompt's f-string: "(默认返回干支年和农历日期；仅在要求查询宜忌信息时才返回本日宜忌)"
    # So we don't need an if/else here to change the key or parameters for that part.
    # The goodThings and badThings are passed, and the translation string will determine display.

    response_text += get_text("LUNAR_INFO_DETAILS", **details_params)

    return ActionResponse(Action.REQLLM, response_text, None)
