# main/xiaozhi-server/locales/fr_fr.py
translations = {
    "HELLO_WORLD": "[PLACEHOLDER] Bonjour le monde",
    "WEATHER_SUNNY": "[PLACEHOLDER] Ensoleillé",
    "WEATHER_CLOUDY": "[PLACEHOLDER] Nuageux",
    "WEATHER_LOCATION_NOT_FOUND": "[PLACEHOLDER] Ville non trouvée : {location}, veuillez vérifier le lieu.",
    "WEATHER_REQUEST_FAILED": "[PLACEHOLDER] Échec de la demande météo.",
    "NEWS_FETCH_ERROR": "[PLACEHOLDER] Désolé, une erreur s'est produite lors de la récupération des actualités. Veuillez réessayer plus tard.",
    "SERVER_SECRET_VALIDATION_FAILED": "[PLACEHOLDER] Échec de la validation du secret du serveur.",
    "CANNOT_GET_SERVER_INSTANCE": "[PLACEHOLDER] Impossible d'obtenir l'instance du serveur.",
    "CONFIG_UPDATE_FAILED_ERROR": "[PLACEHOLDER] Échec de la mise à jour de la configuration: {error}",
    "CONFIG_UPDATE_FAILED": "[PLACEHOLDER] Échec de la mise à jour de la configuration du serveur.",
    "CONFIG_UPDATE_SUCCESS": "[PLACEHOLDER] Configuration mise à jour avec succès.",
    "WAKEUP_GREETING": "[PLACEHOLDER] Hé, salut !",
    "TIME_CURRENT_DATE_TIME": "[PLACEHOLDER] Date actuelle : {current_date}, Heure actuelle : {current_time}, {current_weekday}",
    "LUNAR_INFO_PROMPT": "[PLACEHOLDER] Répondez à la demande de l'utilisateur en fonction des informations suivantes et fournissez des informations relatives à {query}：\n",
    "LUNAR_INFO_DETAILS": (
        "[PLACEHOLDER] Date grégorienne actuelle : {current_date}, Heure actuelle : {current_time}, {current_weekday}\n"
        "Informations lunaires：\n"
        "Année {lunarYearCn} {lunarMonthCn}{lunarDayCn}\n"
        "Branches Célestes et Troncs Terrestres: Année {year8Char} Mois {month8Char} Jour {day8Char}\n"
        "Zodiaque: Année du {chineseYearZodiac}\n"
        "BaZi: {full8Char}\n"
        "Jours fériés aujourd'hui: {holidays}\n"
        "Terme solaire aujourd'hui: {todaySolarTerms}\n"
        "Prochain terme solaire: {nextSolarTerm} {nextSolarTermYear}-{nextSolarTermDate_month}-{nextSolarTermDate_day}\n"
        "Table des termes solaires de cette année: {thisYearSolarTermsDic}\n"
        "Conflit du zodiaque: {chineseZodiacClash}\n"
        "Constellation: {starZodiac}\n"
        "Nayin: {nayin}\n"
        "Tabous de Peng Zu: {pengTaboo}\n"
        "Jour de service: {today12DayOfficer_officer}\n"
        "Dieu de service: {today12DayOfficer_god}({today12DayOfficer_luck})\n"
        "Vingt-huit loges: {the28Stars}\n"
        "Direction des dieux chanceux: {luckyGodsDirection}\n"
        "Dieu fœtal d'aujourd'hui: {fetalGod}\n"
        "Convient pour: {goodThings}\n"
        "Ne convient pas pour: {badThings}\n"
        "(Par défaut, retourne l'année干支 et la date lunaire ; ne retourne les informations宜忌 du jour que si demandé)"
    ),
    "DEFAULT_LUNAR_QUERY": "[PLACEHOLDER] Interroger par défaut l'année 干支 et la date lunaire",
    "MONDAY": "[PLACEHOLDER] Lundi",
    "TUESDAY": "[PLACEHOLDER] Mardi",
    "WEDNESDAY": "[PLACEHOLDER] Mercredi",
    "THURSDAY": "[PLACEHOLDER] Jeudi",
    "FRIDAY": "[PLACEHOLDER] Vendredi",
    "SATURDAY": "[PLACEHOLDER] Samedi",
    "SUNDAY": "[PLACEHOLDER] Dimanche",

    # Keys for get_weather.py
    "WEATHER_REPORT_INTRO": "[PLACEHOLDER] Vous avez recherché l'emplacement : {city_name}\n\nMétéo actuelle : {current_abstract}\n",
    "WEATHER_REPORT_DETAILS_HEADER": "[PLACEHOLDER] Paramètres détaillés :\n",
    "WEATHER_REPORT_PARAM_ITEM": "[PLACEHOLDER]  · {key}: {value}\n",
    "WEATHER_REPORT_FORECAST_HEADER": "[PLACEHOLDER] \nPrévisions pour les 7 prochains jours :\n",
    "WEATHER_REPORT_FORECAST_ITEM": "[PLACEHOLDER] {date}: {weather}, Température {low_temp}~{high_temp}\n",
    "WEATHER_REPORT_PROMPT_SPECIFIC_DAY": "[PLACEHOLDER] \n(Si vous avez besoin de la météo spécifique pour un jour, veuillez m'indiquer la date)",
    "WEATHER_CONDITION_UNKNOWN": "[PLACEHOLDER] Inconnu",
    "WEATHER_CODES": {
        "100": "[P] Ensoleillé", "101": "[P] Nuageux", "102": "[P] Peu nuageux", "103": "[P] Partiellement nuageux", "104": "[P] Couvert",
        "150": "[P] Ensoleillé (nuit)", "151": "[P] Nuageux (nuit)", "152": "[P] Peu nuageux (nuit)", "153": "[P] Partiellement nuageux (nuit)",
        "300": "[P] Averses", "301": "[P] Fortes averses", "302": "[P] Orages", "303": "[P] Orages violents",
        "304": "[P] Orages avec grêle", "305": "[P] Pluie faible", "306": "[P] Pluie modérée", "307": "[P] Forte pluie",
        "308": "[P] Pluie extrême", "309": "[P] Bruine", "310": "[P] Pluie torrentielle", "311": "[P] Fortes pluies torrentielles",
        "312": "[P] Très fortes pluies torrentielles", "313": "[P] Pluie verglaçante", "314": "[P] Pluie faible à modérée", "315": "[P] Pluie modérée à forte",
        "316": "[P] Forte pluie à torrentielle", "317": "[P] Pluie torrentielle à fortes pluies torrentielles", "318": "[P] Fortes pluies torrentielles à très fortes pluies torrentielles",
        "350": "[P] Averses", "351": "[P] Fortes averses", "399": "[P] Pluie",
        "400": "[P] Neige faible", "401": "[P] Neige modérée", "402": "[P] Forte neige", "403": "[P] Tempête de neige", "404": "[P] Pluie et neige mêlées",
        "405": "[P] Temps de pluie et neige", "406": "[P] Averses de pluie et neige", "407": "[P] Averses de neige", "408": "[P] Neige faible à modérée",
        "409": "[P] Neige modérée à forte", "410": "[P] Forte neige à tempête de neige", "456": "[P] Averses de pluie et neige", "457": "[P] Averses de neige", "499": "[P] Neige",
        "500": "[P] Brume légère", "501": "[P] Brouillard", "502": "[P] Brume sèche", "503": "[P] Chasse-sable", "504": "[P] Poussière flottante",
        "507": "[P] Tempête de sable", "508": "[P] Forte tempête de sable", "509": "[P] Brouillard dense", "510": "[P] Fort brouillard dense",
        "511": "[P] Brume sèche modérée", "512": "[P] Brume sèche épaisse", "513": "[P] Brume sèche sévère", "514": "[P] Grand brouillard",
        "515": "[P] Très fort brouillard dense",
        "900": "[P] Chaud", "901": "[P] Froid", "999": "[P] Inconnu"
    },

    # Keys for get_news_from_chinanews.py
    "NEWS_NO_TITLE": "[PLACEHOLDER] Sans titre",
    "NEWS_NO_DESCRIPTION": "[PLACEHOLDER] Sans description",
    "NEWS_UNKNOWN_TIME": "[PLACEHOLDER] Heure inconnue",
    "NEWS_RSS_FETCH_ERROR": "[PLACEHOLDER] Échec de la récupération du flux RSS: {error}",
    "NEWS_DETAIL_FETCH_ERROR": "[PLACEHOLDER] Impossible d'obtenir le contenu détaillé",
    "NEWS_NO_RECENT_NEWS": "[PLACEHOLDER] Désolé, aucune actualité récente trouvée. Veuillez d'abord récupérer une actualité.",
    "NEWS_NO_LINK_FOR_DETAIL": "[PLACEHOLDER] Désolé, cette actualité n'a pas de lien disponible pour obtenir le contenu détaillé.",
    "NEWS_DETAIL_FETCH_FAILED": "[PLACEHOLDER] Désolé, impossible d'obtenir le contenu détaillé de « {title} ». Le lien est peut-être invalide ou la structure du site a changé.",
    "NEWS_DETAIL_REPORT_PROMPT": (
        "[PLACEHOLDER] Répondez à la demande de détails de l'actualité de l'utilisateur en {lang} en fonction des données suivantes :\n\n"
        "Titre: {title}\n"
        "Contenu détaillé: {detail_content}\n\n"
        "(Veuillez résumer le contenu de l'actualité ci-dessus, extraire les informations clés et les diffuser à l'utilisateur de manière naturelle et fluide, "
        "ne mentionnez pas qu'il s'agit d'un résumé, comme si vous racontiez une histoire complète)"
    ),
    "NEWS_LIST_FETCH_FAILED": "[PLACEHOLDER] Désolé, impossible de récupérer les informations sur les actualités. Veuillez réessayer plus tard.",
    "NEWS_LIST_REPORT_PROMPT": (
        "[PLACEHOLDER] Répondez à la demande d'actualités de l'utilisateur en {lang} en fonction des données suivantes :\n\n"
        "Titre: {title}\n"
        "Date de publication: {pubDate}\n"
        "Contenu: {description}\n\n"
        "(Veuillez diffuser cette actualité à l'utilisateur de manière naturelle et fluide, vous pouvez résumer le contenu de manière appropriée, "
        "lisez simplement l'actualité directement, sans contenu supplémentaire inutile. "
        "Si l'utilisateur demande plus de détails, informez-le qu'il peut dire 'Veuillez présenter cette actualité en détail' pour obtenir plus d'informations)"
    ),
    "NEWS_CATEGORY_SOCIETY": "[PLACEHOLDER] Société",
    "NEWS_CATEGORY_WORLD": "[PLACEHOLDER] Monde",
    "NEWS_CATEGORY_FINANCE": "[PLACEHOLDER] Finance",
    "NEWS_CATEGORY_MAP_SOCIETY": "society", # These are keys for config, should remain as-is
    "NEWS_CATEGORY_MAP_WORLD": "world",   # These are keys for config, should remain as-is
    "NEWS_CATEGORY_MAP_FINANCE": "finance", # These are keys for config, should remain as-is
}
