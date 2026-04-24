import random
import json
import os
import asyncio
from datetime import datetime, timedelta
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = 'YOUR_BOT_TOKEN_HERE'
WEBAPP_URL = 'https://your-domain.com'

# ==================== НАЗВАНИЯ РАКЕТ (1-100 уровень) ====================

ROCKET_NAMES = {
    1: "🪵 Деревянная стрела", 2: "🪵 Берёзовая щепка", 3: "🪵 Сосновая шишка",
    4: "🪵 Дубовый лист", 5: "🪵 Кленовый вертолётик", 6: "🪵 Осиновый кол",
    7: "🪵 Ясеневый лучик", 8: "🪵 Тополиный пух", 9: "🪵 Липовый цвет",
    10: "🪵 Ивовая ветвь", 11: "⚙️ Железный гвоздь", 12: "⚙️ Стальная пружина",
    13: "⚙️ Чугунная гиря", 14: "⚙️ Металлическая банка", 15: "⚙️ Ржавый болт",
    16: "⚙️ Стальной трос", 17: "⚙️ Железный панцирь", 18: "⚙️ Металлолом",
    19: "⚙️ Стальной кулак", 20: "⚙️ Железный сердечник", 21: "🥉 Бронзовая монета",
    22: "🥉 Бронзовый кубок", 23: "🥉 Бронзовый щит", 24: "🥉 Бронзовый дракон",
    25: "🥉 Бронзовый сокол", 26: "🥉 Бронзовый лев", 27: "🥉 Бронзовая колесница",
    28: "🥉 Бронзовый трон", 29: "🥉 Бронзовый меч", 30: "🥉 Бронзовый век",
    31: "🥈 Серебряная искра", 32: "🥈 Серебряный луч", 33: "🥈 Серебряный дождь",
    34: "🥈 Серебряный сокол", 35: "🥈 Серебряная звезда", 36: "🥈 Серебряный ветер",
    37: "🥈 Серебряная молния", 38: "🥈 Серебряный купол", 39: "🥈 Серебряный феникс",
    40: "🥈 Серебряный престол", 41: "🥇 Золотая пыль", 42: "🥇 Золотой самородок",
    43: "🥇 Золотой орел", 44: "🥇 Золотая колесница", 45: "🥇 Золотой дракон",
    46: "🥇 Золотая корона", 47: "🥇 Золотой скипетр", 48: "🥇 Золотая империя",
    49: "🥇 Золотой бог", 50: "🥇 Золотой век", 51: "💎 Платиновая искра",
    52: "💎 Платиновый кристалл", 53: "💎 Платиновый лев", 54: "💎 Платиновая комета",
    55: "💎 Платиновый орел", 56: "💎 Платиновый трон", 57: "💎 Платиновая империя",
    58: "💎 Платиновый феникс", 59: "💎 Платиновая звезда", 60: "💎 Платиновый властелин",
    61: "✨ Алмазная крошка", 62: "✨ Алмазный осколок", 63: "✨ Алмазный луч",
    64: "✨ Алмазный щит", 65: "✨ Алмазный сокол", 66: "✨ Алмазная корона",
    67: "✨ Алмазный дракон", 68: "✨ Алмазный феникс", 69: "✨ Алмазный бог",
    70: "✨ Алмазный век", 71: "🌌 Космический странник", 72: "🌌 Звёздный пилигрим",
    73: "🌌 Галактический скиталец", 74: "🌌 Туманный сокол", 75: "🌌 Звёздный дракон",
    76: "🌌 Галактический лев", 77: "🌌 Космический феникс", 78: "🌌 Звёздный властелин",
    79: "🌌 Галактический император", 80: "🌌 Космический бог", 81: "⭐ Легенда Млечного Пути",
    82: "⭐ Повелитель Андромеды", 83: "⭐ Хранитель Туманности", 84: "⭐ Звездный король",
    85: "⭐ Галактический герой", 86: "⭐ Космический легионер", 87: "⭐ Звёздный капитан",
    88: "⭐ Туманный лорд", 89: "⭐ Астральный князь", 90: "⭐ Легендарный властелин",
    91: "👑 Бог Вселенной", 92: "👑 Создатель Галактик", 93: "👑 Пожиратель Солнц",
    94: "👑 Повелитель Времени", 95: "👑 Хранитель Вечности", 96: "👑 Властелин Пустоты",
    97: "👑 Император Бесконечности", 98: "👑 Архитектор Реальности",
    99: "👑 Творец Мироздания", 100: "🔱 Абсолют",
}

# ==================== НАЗВАНИЯ ПОСЛЕ ЧЁРНОЙ ДЫРЫ (1-50) ====================

BLACKHOLE_ROCKET_NAMES = {
    1: "🌑 Тень Чёрной Дыры", 2: "🌑 Квантовая флуктуация", 3: "🌑 Сингулярность",
    4: "🌑 Гравитационный коллапс", 5: "🌑 Искривлённое пространство", 6: "🌑 Тёмная материя",
    7: "🌑 Гамма-всплеск", 8: "🌑 Кротовая нора", 9: "🌑 Космическая струна", 10: "🌑 Нулевая точка",
    11: "🕳️ Изогнутый луч", 12: "🕳️ Искажённая реальность", 13: "🕳️ Парадоксальный странник",
    14: "🕳️ Квантовый скачок", 15: "🕳️ Временная петля", 16: "🕳️ Пятое измерение",
    17: "🕳️ Параллельный мир", 18: "🕳️ Альтернативная вселенная", 19: "🕳️ Иной план бытия",
    20: "🕳️ За гранью реальности", 21: "🌀 Космический вихрь", 22: "🌀 Звёздный смерч",
    23: "🌀 Галактический торнадо", 24: "🌀 Туманный ураган", 25: "🌀 Квантовый шторм",
    26: "🌀 Эфирный тайфун", 27: "🌀 Астральный циклон", 28: "🌀 Незримая буря",
    29: "🌀 Бесконечный водоворот", 30: "🌀 Абсолютный хаос", 31: "⚫ Тёмный феникс",
    32: "⚫ Чёрный дракон", 33: "⚫ Ночной сокол", 34: "⚫ Теневой лев", 35: "⚫ Мракоборец",
    36: "⚫ Темнотворец", 37: "⚫ Сумрачный властелин", 38: "⚫ Ночной король",
    39: "⚫ Тёмный император", 40: "⚫ Абсолютная тьма", 41: "🌠 Возрождённый",
    42: "🌠 Новый рассвет", 43: "🌠 Очищенный светом", 44: "🌠 Перерождённый из пепла",
    45: "🌠 Заря новой эры", 46: "🌠 Просветлённый", 47: "🌠 Искуплённый звездой",
    48: "🌠 Восставший из бездны", 49: "🌠 Феникс возрождения", 50: "🔱 Эволюционировавший абсолют",
}

# ==================== ПЛАНЕТЫ (30 штук) ====================

PLANETS = {
    "Меркурий": {"distance": 100, "reward": 50, "coins": 5, "min_level": 1, "galaxy": "Млечный Путь", "ore": "iron"},
    "Венера": {"distance": 150, "reward": 80, "coins": 8, "min_level": 2, "galaxy": "Млечный Путь", "ore": "iron"},
    "Земля": {"distance": 0, "reward": 30, "coins": 3, "min_level": 1, "galaxy": "Млечный Путь", "ore": "iron", "is_home": True},
    "Марс": {"distance": 200, "reward": 100, "coins": 10, "min_level": 2, "galaxy": "Млечный Путь", "ore": "iron"},
    "Юпитер": {"distance": 400, "reward": 200, "coins": 20, "min_level": 5, "galaxy": "Млечный Путь", "ore": "titanium"},
    "Сатурн": {"distance": 500, "reward": 250, "coins": 25, "min_level": 7, "galaxy": "Млечный Путь", "ore": "titanium"},
    "Уран": {"distance": 600, "reward": 300, "coins": 30, "min_level": 9, "galaxy": "Млечный Путь", "ore": "titanium"},
    "Нептун": {"distance": 700, "reward": 350, "coins": 35, "min_level": 11, "galaxy": "Млечный Путь", "ore": "titanium"},
    "Плутон": {"distance": 800, "reward": 400, "coins": 40, "min_level": 13, "galaxy": "Пояс Койпера", "ore": "platinum"},
    "Эрида": {"distance": 900, "reward": 450, "coins": 45, "min_level": 15, "galaxy": "Пояс Койпера", "ore": "platinum"},
    "Макемаке": {"distance": 1000, "reward": 500, "coins": 50, "min_level": 17, "galaxy": "Пояс Койпера", "ore": "platinum"},
    "Хаумеа": {"distance": 1100, "reward": 550, "coins": 55, "min_level": 19, "galaxy": "Пояс Койпера", "ore": "platinum"},
    "TRAPPIST-1e": {"distance": 1200, "reward": 600, "coins": 60, "min_level": 21, "galaxy": "TRAPPIST-1", "ore": "uranium"},
    "TRAPPIST-1f": {"distance": 1300, "reward": 650, "coins": 65, "min_level": 23, "galaxy": "TRAPPIST-1", "ore": "uranium"},
    "TRAPPIST-1g": {"distance": 1400, "reward": 700, "coins": 70, "min_level": 25, "galaxy": "TRAPPIST-1", "ore": "uranium"},
    "Проксима b": {"distance": 2000, "reward": 1000, "coins": 100, "min_level": 27, "galaxy": "Альфа Центавра", "ore": "uranium"},
    "Проксима c": {"distance": 2200, "reward": 1100, "coins": 110, "min_level": 29, "galaxy": "Альфа Центавра", "ore": "uranium"},
    "Проксима d": {"distance": 2400, "reward": 1200, "coins": 120, "min_level": 31, "galaxy": "Альфа Центавра", "ore": "uranium"},
    "Кеплер-22b": {"distance": 3000, "reward": 1500, "coins": 150, "min_level": 33, "galaxy": "Кеплер", "ore": "uranium"},
    "Кеплер-452b": {"distance": 3200, "reward": 1600, "coins": 160, "min_level": 36, "galaxy": "Кеплер", "ore": "uranium"},
    "Кеплер-186f": {"distance": 3400, "reward": 1700, "coins": 170, "min_level": 39, "galaxy": "Кеплер", "ore": "uranium"},
    "Gliese 581g": {"distance": 4000, "reward": 2000, "coins": 200, "min_level": 42, "galaxy": "Глизе", "ore": "uranium"},
    "Gliese 581d": {"distance": 4200, "reward": 2100, "coins": 210, "min_level": 45, "galaxy": "Глизе", "ore": "uranium"},
    "HD 40307g": {"distance": 4500, "reward": 2250, "coins": 225, "min_level": 48, "galaxy": "HD 40307", "ore": "uranium"},
    "Татуин": {"distance": 5000, "reward": 2500, "coins": 250, "min_level": 51, "galaxy": "Звезда Смерти", "ore": "uranium"},
    "Нейтрония": {"distance": 8000, "reward": 4000, "coins": 400, "min_level": 60, "galaxy": "Нейтронная Звезда", "ore": "uranium"},
    "Андромеда-1": {"distance": 10000, "reward": 5000, "coins": 500, "min_level": 70, "galaxy": "Андромеда", "ore": "uranium"},
    "Андромеда-2": {"distance": 12000, "reward": 6000, "coins": 600, "min_level": 80, "galaxy": "Андромеда", "ore": "uranium"},
    "Магелланово Облако": {"distance": 15000, "reward": 7500, "coins": 750, "min_level": 90, "galaxy": "Магелланово Облако", "ore": "uranium"},
    "Край Вселенной": {"distance": 20000, "reward": 10000, "coins": 1000, "min_level": 100, "galaxy": "Неизведанное", "ore": "uranium"},
}

# ==================== ПЛАНЕТЫ ПОСЛЕ ЧЁРНОЙ ДЫРЫ ====================

BLACKHOLE_PLANETS = {
    "🌑 Теневая Земля": {"distance": 500, "reward": 1000, "coins": 100, "min_level": 1, "galaxy": "Перевёрнутая Реальность", "ore": "dark_matter"},
    "🌀 Квантовый Меркурий": {"distance": 800, "reward": 1500, "coins": 150, "min_level": 2, "galaxy": "Квантовая Бездна", "ore": "dark_matter"},
    "🕳️ Искажённая Венера": {"distance": 1000, "reward": 2000, "coins": 200, "min_level": 3, "galaxy": "Зеркальный Мир", "ore": "antimatter"},
    "⚫ Чёрный Марс": {"distance": 1500, "reward": 2500, "coins": 250, "min_level": 5, "galaxy": "Тёмная Галактика", "ore": "dark_matter"},
    "🔥 Пылающий Юпитер": {"distance": 2000, "reward": 3000, "coins": 300, "min_level": 7, "galaxy": "Галактика Хаоса", "ore": "antimatter"},
    "❄️ Ледяной Сатурн": {"distance": 2500, "reward": 3500, "coins": 350, "min_level": 9, "galaxy": "Криогенная Туманность", "ore": "dark_matter"},
    "🌊 Океанский Уран": {"distance": 3000, "reward": 4000, "coins": 400, "min_level": 11, "galaxy": "Аквамариновая Бездна", "ore": "antimatter"},
    "💨 Газовый Нептун": {"distance": 3500, "reward": 4500, "coins": 450, "min_level": 13, "galaxy": "Штормовая Галактика", "ore": "dark_matter"},
    "🌋 Вулканический Плутон": {"distance": 4000, "reward": 5000, "coins": 500, "min_level": 15, "galaxy": "Огненный Пояс", "ore": "antimatter"},
    "✨ Хрустальная Эрида": {"distance": 5000, "reward": 6000, "coins": 600, "min_level": 18, "galaxy": "Стеклянная Туманность", "ore": "gem"},
    "🎭 Иллюзорный TRAPPIST": {"distance": 6000, "reward": 7000, "coins": 700, "min_level": 21, "galaxy": "Миражевая Система", "ore": "dark_matter"},
    "⚡ Электрический Кеплер": {"distance": 7000, "reward": 8000, "coins": 800, "min_level": 24, "galaxy": "Грозовая Бездна", "ore": "antimatter"},
    "🧬 Органический Глизе": {"distance": 8000, "reward": 9000, "coins": 900, "min_level": 27, "galaxy": "Живая Туманность", "ore": "gem"},
    "🤖 Механический Татуин": {"distance": 9000, "reward": 10000, "coins": 1000, "min_level": 30, "galaxy": "Киберпространство", "ore": "antimatter"},
    "🎮 Пиксельная Нейтрония": {"distance": 10000, "reward": 12000, "coins": 1200, "min_level": 33, "galaxy": "Кодовая Реальность", "ore": "gem"},
    "🎨 Сюрреалистическая Андромеда": {"distance": 12000, "reward": 15000, "coins": 1500, "min_level": 36, "galaxy": "Сонное Царство", "ore": "dark_matter"},
    "📖 Библиотечный Магеллан": {"distance": 14000, "reward": 18000, "coins": 1800, "min_level": 39, "galaxy": "Астральная Библиотека", "ore": "gem"},
    "🎵 Музыкальный Космос": {"distance": 16000, "reward": 21000, "coins": 2100, "min_level": 42, "galaxy": "Гармоничная Сфера", "ore": "antimatter"},
    "🌈 Радужный Закат": {"distance": 18000, "reward": 25000, "coins": 2500, "min_level": 45, "galaxy": "Хроматическое Измерение", "ore": "gem"},
    "⌛ Временная Петля": {"distance": 20000, "reward": 30000, "coins": 3000, "min_level": 48, "galaxy": "Хроносфера", "ore": "antimatter"},
}

# ==================== ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ ====================

def get_rocket_name(level, is_blackhole=False):
    if is_blackhole:
        return BLACKHOLE_ROCKET_NAMES.get(level, f"🌌 Перерождённый {level}")
    return ROCKET_NAMES.get(level, f"🚀 Космический {level}")

def get_rocket_stats(level, is_blackhole=False):
    if is_blackhole:
        return 100 + level * 15, 1000 + level * 100, 500 + level * 50, 5000 * level
    return 10 + level * 2, 100 + level * 10, 50 + level * 5, 100 * level

def get_available_planets(game):
    return BLACKHOLE_PLANETS if game.is_blackhole else PLANETS

# ==================== КЛАСС ИГРОКА ====================

class RocketGame:
    def __init__(self, user_id, username):
        self.user_id = user_id
        self.username = username
        self.rocket_level = 1
        self.is_blackhole = False
        self.blackhole_count = 0
        self.fuel = 100
        self.max_fuel = 100
        self.speed = 10
        self.cargo_capacity = 50
        self.meteorites = 0
        self.cosmo_coins = 100
        self.iron = 0
        self.titanium = 0
        self.platinum = 0
        self.uranium = 0
        self.dark_matter = 0
        self.antimatter = 0
        self.gem = 0
        self.explored_planets = ["Земля"]
        self.explored_galaxies = ["Млечный Путь"]
        self.achievements = []
        self.current_location = "Земля"
        self.xp = 0
        self.level = 1
        self.total_meteorites_mined = 0
        self.total_coins_earned = 0
        self.last_daily = None
        self.daily_streak = 0

    def to_dict(self):
        return {
            'user_id': self.user_id, 'username': self.username, 'rocket_level': self.rocket_level,
            'is_blackhole': self.is_blackhole, 'blackhole_count': self.blackhole_count,
            'fuel': self.fuel, 'max_fuel': self.max_fuel, 'speed': self.speed,
            'cargo_capacity': self.cargo_capacity, 'meteorites': self.meteorites,
            'cosmo_coins': self.cosmo_coins, 'iron': self.iron, 'titanium': self.titanium,
            'platinum': self.platinum, 'uranium': self.uranium, 'dark_matter': self.dark_matter,
            'antimatter': self.antimatter, 'gem': self.gem, 'explored_planets': self.explored_planets,
            'explored_galaxies': self.explored_galaxies, 'achievements': self.achievements,
            'current_location': self.current_location, 'xp': self.xp, 'level': self.level,
            'total_meteorites_mined': self.total_meteorites_mined,
            'total_coins_earned': self.total_coins_earned,
            'last_daily': self.last_daily, 'daily_streak': self.daily_streak
        }

    @classmethod
    def from_dict(cls, data):
        game = cls(data['user_id'], data.get('username', 'Unknown'))
        game.rocket_level = data['rocket_level']
        game.is_blackhole = data.get('is_blackhole', False)
        game.blackhole_count = data.get('blackhole_count', 0)
        game.fuel = data['fuel']
        game.max_fuel = data['max_fuel']
        game.speed = data['speed']
        game.cargo_capacity = data['cargo_capacity']
        game.meteorites = data['meteorites']
        game.cosmo_coins = data['cosmo_coins']
        game.iron = data['iron']
        game.titanium = data['titanium']
        game.platinum = data['platinum']
        game.uranium = data['uranium']
        game.dark_matter = data.get('dark_matter', 0)
        game.antimatter = data.get('antimatter', 0)
        game.gem = data.get('gem', 0)
        game.explored_planets = data['explored_planets']
        game.explored_galaxies = data['explored_galaxies']
        game.achievements = data['achievements']
        game.current_location = data['current_location']
        game.xp = data['xp']
        game.level = data['level']
        game.total_meteorites_mined = data.get('total_meteorites_mined', 0)
        game.total_coins_earned = data.get('total_coins_earned', 0)
        game.last_daily = data.get('last_daily')
        game.daily_streak = data.get('daily_streak', 0)
        return game

PLAYERS = {}

def save_data():
    with open('starrocket.json', 'w', encoding='utf-8') as f:
        json.dump({uid: game.to_dict() for uid, game in PLAYERS.items()}, f, ensure_ascii=False, indent=2)

def load_data():
    global PLAYERS
    if os.path.exists('starrocket.json'):
        with open('starrocket.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            for uid, game_data in data.items():
                PLAYERS[int(uid)] = RocketGame.from_dict(game_data)

ACHIEVEMENTS = {
    "first_flight": {"name": "🌠 Первый полёт", "desc": "Соверши первое путешествие", "reward": 100},
    "miner_100": {"name": "⛏️ Шахтёр", "desc": "Добудь 100 метеоритов", "reward": 200},
    "miner_1000": {"name": "⛏️ Горный мастер", "desc": "Добудь 1000 метеоритов", "reward": 500},
    "rocket_10": {"name": "🚀 Исследователь", "desc": "Достигни 10 уровня", "reward": 1000},
    "rocket_25": {"name": "🌟 Космический странник", "desc": "Достигни 25 уровня", "reward": 2500},
    "rocket_50": {"name": "⭐ Легенда космоса", "desc": "Достигни 50 уровня", "reward": 5000},
    "rocket_100": {"name": "👑 Бог вселенной", "desc": "Достигни 100 уровня", "reward": 50000},
    "planet_hunter": {"name": "🌍 Охотник за планетами", "desc": "Посети 15 планет", "reward": 3000},
    "planet_master": {"name": "🌎 Мастер планет", "desc": "Посети 30 планет", "reward": 10000},
    "millionaire": {"name": "💰 Космический магнат", "desc": "Заработай 100000 монет", "reward": 10000},
    "blackhole_visitor": {"name": "🕳️ Покоритель Чёрной Дыры", "desc": "Войди в Чёрную Дыру", "reward": 50000},
}

def check_achievement(game):
    checks = [
        ("miner_100", game.total_meteorites_mined >= 100), ("miner_1000", game.total_meteorites_mined >= 1000),
        ("rocket_10", game.rocket_level >= 10), ("rocket_25", game.rocket_level >= 25),
        ("rocket_50", game.rocket_level >= 50), ("rocket_100", game.rocket_level >= 100 and not game.is_blackhole),
        ("planet_hunter", len(game.explored_planets) >= 15), ("planet_master", len(game.explored_planets) >= 30),
        ("millionaire", game.total_coins_earned >= 100000),
    ]
    earned = []
    for ach_id, condition in checks:
        if condition and ach_id not in game.achievements:
            game.achievements.append(ach_id)
            game.cosmo_coins += ACHIEVEMENTS[ach_id]['reward']
            earned.append(ACHIEVEMENTS[ach_id]['name'])
    return earned

# ==================== КЛАВИАТУРА ====================

def get_main_keyboard():
    keyboard = [
        [InlineKeyboardButton("🚀 Статус", callback_data='status')],
        [InlineKeyboardButton("🌍 Путешествовать", callback_data='travel')],
        [InlineKeyboardButton("☄️ Собрать метеориты", callback_data='collect')],
        [InlineKeyboardButton("🏭 Переработать", callback_data='refine')],
        [InlineKeyboardButton("💰 Продать", callback_data='sell')],
        [InlineKeyboardButton("🔧 Улучшить", callback_data='upgrade')],
        [InlineKeyboardButton("📅 Бонус", callback_data='daily')],
        [InlineKeyboardButton("🏆 Рейтинг", callback_data='leaderboard')],
        [InlineKeyboardButton("🎖️ Достижения", callback_data='achievements')],
        [InlineKeyboardButton("📊 Статистика", callback_data='stats')],
        [InlineKeyboardButton("🕳️ ЧЁРНАЯ ДЫРА", callback_data='blackhole')],
    ]
    return InlineKeyboardMarkup(keyboard)

# ==================== ОБРАБОТЧИКИ ====================

async def start_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    username = update.effective_user.first_name or update.effective_user.username or f"Player{user_id}"
    if user_id not in PLAYERS:
        PLAYERS[user_id] = RocketGame(user_id, username)
        save_data()
    galaxy = "ИСКАЖЁННАЯ ГАЛАКТИКА" if PLAYERS[user_id].is_blackhole else "МЛЕЧНЫЙ ПУТЬ"
    await update.message.reply_text(
        f"⭐ *STARROCKET* ⭐\n\n🌌 *Галактика:* {galaxy}\n\n"
        f"Добывай → Перерабатывай → Продавай → Прокачивай!\n"
        f"Достигни 100 уровня и войди в Чёрную Дыру!\n\n",
        parse_mode='Markdown', reply_markup=get_main_keyboard()
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id
    if user_id not in PLAYERS:
        PLAYERS[user_id] = RocketGame(user_id, query.from_user.first_name or "Player")
        save_data()
    game = PLAYERS[user_id]

    if query.data == 'status':
        speed, max_fuel, cargo, _ = get_rocket_stats(game.rocket_level, game.is_blackhole)
        max_lvl = 50 if game.is_blackhole else 100
        text = f"🚀 *СТАТУС*\n\nУровень: {game.rocket_level}/{max_lvl}\n"
        text += f"Название: {get_rocket_name(game.rocket_level, game.is_blackhole)}\n"
        text += f"Скорость: {speed}\nТопливо: {game.fuel:.0f}/{max_fuel}\nГруз: {game.meteorites}/{cargo}\n"
        text += f"Монеты: {game.cosmo_coins}\nМетеоритов: {game.meteorites}\n\nЛокация: {game.current_location}"
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'collect':
        _, max_fuel, cargo, _ = get_rocket_stats(game.rocket_level, game.is_blackhole)
        found = random.randint(10, 30) * (1 + game.rocket_level // 20)
        game.meteorites = min(cargo, game.meteorites + found)
        game.total_meteorites_mined += found
        game.fuel = min(max_fuel, game.fuel + random.randint(20, 50) + game.rocket_level // 5)
        game.xp += found // 5
        if game.xp >= game.level * 100:
            game.level += 1
            game.xp = 0
            game.cosmo_coins += game.level * 50
        check_achievement(game)
        save_data()
        await query.edit_message_text(f"☄️ +{found} метеоритов!\n⛽ Восстановлено топливо", reply_markup=get_main_keyboard())

    elif query.data == 'travel':
        planets = get_available_planets(game)
        speed, max_fuel, _, _ = get_rocket_stats(game.rocket_level, game.is_blackhole)
        keyboard = [[InlineKeyboardButton(name, callback_data=f'travel_{name}')] for name in planets if planets[name]['min_level'] <= game.rocket_level]
        keyboard.append([InlineKeyboardButton("◀️ Назад", callback_data='back')])
        await query.edit_message_text(f"🌍 *КУДА ЛЕТИМ?*\n\nТопливо: {game.fuel:.0f}/{max_fuel}\nСкорость: {speed}",
                                      parse_mode='Markdown', reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith('travel_'):
        planet_name = query.data.replace('travel_', '')
        planets = get_available_planets(game)
        if planet_name not in planets:
            await query.edit_message_text("Планета не найдена!", reply_markup=get_main_keyboard())
            return
        planet = planets[planet_name]
        speed, max_fuel, cargo, _ = get_rocket_stats(game.rocket_level, game.is_blackhole)
        fuel_needed = planet['distance'] / speed
        if game.fuel < fuel_needed:
            await query.edit_message_text(f"❌ Не хватает топлива! Нужно {fuel_needed:.1f}", reply_markup=get_main_keyboard())
            return
        for frame in ["🚀 3...", "🚀🚀 2...", "🚀🚀🚀 1...", "🚀🚀🚀🚀 ПУСК!"]:
            await query.edit_message_text(f"🎬 *ПОЛЁТ НА {planet_name}*\n\n{frame}", parse_mode='Markdown')
            await asyncio.sleep(0.5)
        for i in range(11):
            prog = i * 10
            bar = "█" * i + "░" * (10 - i)
            await query.edit_message_text(f"🚀 *ПОЛЁТ* {prog}%\n\n[{bar}]", parse_mode='Markdown')
            await asyncio.sleep(0.3)
        game.fuel -= fuel_needed
        game.current_location = planet_name
        game.meteorites = min(cargo, game.meteorites + planet['reward'])
        game.cosmo_coins += planet['coins']
        game.total_coins_earned += planet['coins']
        game.xp += 100
        if game.xp >= game.level * 100:
            game.level += 1
            game.xp = 0
            game.cosmo_coins += game.level * 50
        if planet_name not in game.explored_planets:
            game.explored_planets.append(planet_name)
        new_ach = check_achievement(game)
        save_data()
        text = f"✅ *ПРИБЫЛИ НА {planet_name}*\n\n+{planet['reward']}☄️ +{planet['coins']}🪙 +100⭐"
        if new_ach:
            text += "\n\n🎉 *ДОСТИЖЕНИЯ!*\n" + "\n".join(new_ach)
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'upgrade':
        max_lvl = 50 if game.is_blackhole else 100
        if game.rocket_level >= max_lvl:
            await query.edit_message_text("Ты достиг максимума! Иди в Чёрную Дыру!", reply_markup=get_main_keyboard())
            return
        next_lvl = game.rocket_level + 1
        _, _, _, cost = get_rocket_stats(next_lvl, game.is_blackhole)
        await query.edit_message_text(f"🔧 *УЛУЧШЕНИЕ*\n\n{game.rocket_level} → {next_lvl}\nСтоимость: {cost}🪙\nТвои монеты: {game.cosmo_coins}",
                                      parse_mode='Markdown', reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("✅ Улучшить", callback_data='upgrade_confirm')]]))

    elif query.data == 'upgrade_confirm':
        max_lvl = 50 if game.is_blackhole else 100
        if game.rocket_level >= max_lvl:
            await query.edit_message_text("Максимальный уровень!", reply_markup=get_main_keyboard())
            return
        next_lvl = game.rocket_level + 1
        _, _, _, cost = get_rocket_stats(next_lvl, game.is_blackhole)
        if game.cosmo_coins >= cost:
            game.cosmo_coins -= cost
            game.rocket_level = next_lvl
            speed, max_fuel, cargo, _ = get_rocket_stats(game.rocket_level, game.is_blackhole)
            game.max_fuel = max_fuel
            game.cargo_capacity = cargo
            game.fuel = max_fuel
            check_achievement(game)
            save_data()
            await query.edit_message_text(f"✅ Улучшено до {game.rocket_level} уровня!\nНазвание: {get_rocket_name(game.rocket_level, game.is_blackhole)}",
                                          parse_mode='Markdown', reply_markup=get_main_keyboard())
        else:
            await query.edit_message_text(f"❌ Не хватает монет! Нужно {cost}", reply_markup=get_main_keyboard())

    elif query.data == 'daily':
        today = datetime.now().date()
        if game.last_daily:
            last = datetime.fromisoformat(game.last_daily).date()
            if last == today:
                await query.edit_message_text("Бонус уже получен сегодня!", reply_markup=get_main_keyboard())
                return
            game.daily_streak = game.daily_streak + 1 if last == today - timedelta(days=1) else 1
        else:
            game.daily_streak = 1
        bonus = min(5000, 100 + game.rocket_level * 2 + game.daily_streak * 50)
        game.cosmo_coins += bonus
        game.last_daily = today.isoformat()
        save_data()
        await query.edit_message_text(f"📅 *ЕЖЕДНЕВНЫЙ БОНУС!*\n\nСтрик: {game.daily_streak} дней\n+{bonus}🪙",
                                      parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'blackhole':
        if game.rocket_level < 100 and not game.is_blackhole:
            await query.edit_message_text("Нужен 100 уровень для входа в Чёрную Дыру!", reply_markup=get_main_keyboard())
            return
        if not game.is_blackhole:
            game.is_blackhole = True
            game.blackhole_count += 1
            game.rocket_level = 1
            speed, max_fuel, cargo, _ = get_rocket_stats(1, True)
            game.speed, game.max_fuel, game.cargo_capacity = speed, max_fuel, cargo
            game.fuel = max_fuel
            game.current_location = list(BLACKHOLE_PLANETS.keys())[0]
            if "blackhole_visitor" not in game.achievements:
                game.achievements.append("blackhole_visitor")
                game.cosmo_coins += ACHIEVEMENTS["blackhole_visitor"]["reward"]
            save_data()
            await query.edit_message_text("🕳️ *ВЫ ВОШЛИ В ЧЁРНУЮ ДЫРУ!*\n\nДобро пожаловать в Искажённую Галактику!",
                                          parse_mode='Markdown', reply_markup=get_main_keyboard())
        else:
            game.is_blackhole = False
            game.rocket_level = 100
            speed, max_fuel, cargo, _ = get_rocket_stats(100, False)
            game.speed, game.max_fuel, game.cargo_capacity = speed, max_fuel, cargo
            game.fuel = max_fuel
            game.current_location = "Земля"
            save_data()
            await query.edit_message_text("🌌 *ВОЗВРАЩЕНИЕ В МЛЕЧНЫЙ ПУТЬ*", parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'leaderboard':
        top = sorted(PLAYERS.values(), key=lambda x: (x.is_blackhole, x.rocket_level), reverse=True)[:10]
        text = "🏆 *РЕЙТИНГ*\n\n"
        for i, p in enumerate(top, 1):
            medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"{i}."
            galaxy = "🌀" if p.is_blackhole else "⭐"
            text += f"{medal} {galaxy} {p.username} - {p.rocket_level} ур.\n"
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'achievements':
        text = "🎖️ *ДОСТИЖЕНИЯ*\n\n"
        for aid, ach in ACHIEVEMENTS.items():
            status = "✅" if aid in game.achievements else "❌"
            text += f"{status} {ach['name']}\n└ {ach['desc']} (+{ach['reward']}🪙)\n\n"
        text += f"Получено: {len(game.achievements)}/{len(ACHIEVEMENTS)}"
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'stats':
        max_lvl = 50 if game.is_blackhole else 100
        text = f"📊 *СТАТИСТИКА*\n\n⭐ Уровень: {game.level}\n📈 Опыт: {game.xp}/{game.level*100}\n"
        text += f"☄️ Добыто: {game.total_meteorites_mined}\n💰 Заработано: {game.total_coins_earned}\n"
        text += f"🌍 Планет: {len(game.explored_planets)}/30\n🏆 Достижений: {len(game.achievements)}/{len(ACHIEVEMENTS)}\n"
        text += f"📅 Стрик: {game.daily_streak}\n🌀 Проходов ЧД: {game.blackhole_count}\n\n🚀 {game.rocket_level}/{max_lvl} уровень"
        await query.edit_message_text(text, parse_mode='Markdown', reply_markup=get_main_keyboard())

    elif query.data == 'refine':
        keyboard = []
        if game.meteorites >= 10: keyboard.append([InlineKeyboardButton("🔩 10☄️ → 5 железа", callback_data='refine_iron')])
        if game.meteorites >= 20: keyboard.append([InlineKeyboardButton("🛸 20☄️ → 5 титана", callback_data='refine_titanium')])
        if game.meteorites >= 50: keyboard.append([InlineKeyboardButton("💎 50☄️ → 5 платины", callback_data='refine_platinum')])
        if game.meteorites >= 100: keyboard.append([InlineKeyboardButton("☢️ 100☄️ → 5 урана", callback_data='refine_uranium')])
        keyboard.append([InlineKeyboardButton("◀️ Назад", callback_data='back')])
        await query.edit_message_text(f"🏭 *ПЕРЕРАБОТКА*\n\n☄️ У тебя: {game.meteorites}", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith('refine_'):
        ore = query.data.replace('refine_', '')
        costs = {"iron":10, "titanium":20, "platinum":50, "uranium":100}
        if game.meteorites >= costs[ore]:
            game.meteorites -= costs[ore]
            setattr(game, ore, getattr(game, ore) + 5)
            save_data()
            await query.edit_message_text(f"✅ Переработано в 5 {ore}", reply_markup=get_main_keyboard())
        else:
            await query.edit_message_text(f"❌ Нужно {costs[ore]}☄️", reply_markup=get_main_keyboard())

    elif query.data == 'sell':
        keyboard = []
        if game.iron > 0: keyboard.append([InlineKeyboardButton(f"🔩 Железо ({game.iron})", callback_data='sell_iron')])
        if game.titanium > 0: keyboard.append([InlineKeyboardButton(f"🛸 Титан ({game.titanium})", callback_data='sell_titanium')])
        if game.platinum > 0: keyboard.append([InlineKeyboardButton(f"💎 Платина ({game.platinum})", callback_data='sell_platinum')])
        if game.uranium > 0: keyboard.append([InlineKeyboardButton(f"☢️ Уран ({game.uranium})", callback_data='sell_uranium')])
        keyboard.append([InlineKeyboardButton("💰 ВСЁ", callback_data='sell_all')])
        keyboard.append([InlineKeyboardButton("◀️ Назад", callback_data='back')])
        await query.edit_message_text(f"💰 *ПРОДАЖА*\n\n🪙 Монеты: {game.cosmo_coins}", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith('sell_'):
        if query.data == 'sell_all':
            total = game.iron*5 + game.titanium*15 + game.platinum*40 + game.uranium*100
            if total > 0:
                game.cosmo_coins += total
                game.total_coins_earned += total
                game.iron = game.titanium = game.platinum = game.uranium = 0
                save_data()
                await query.edit_message_text(f"💰 Продано всё! +{total}🪙", reply_markup=get_main_keyboard())
            else:
                await query.edit_message_text("❌ Нет ресурсов!", reply_markup=get_main_keyboard())
        else:
            ore = query.data.replace('sell_', '')
            prices = {"iron":5, "titanium":15, "platinum":40, "uranium":100}
            amount = getattr(game, ore)
            if amount > 0:
                earned = amount * prices[ore]
                game.cosmo_coins += earned
                game.total_coins_earned += earned
                setattr(game, ore, 0)
                save_data()
                await query.edit_message_text(f"💰 +{earned}🪙", reply_markup=get_main_keyboard())

    elif query.data == 'back':
        await query.edit_message_text("⭐ *ГЛАВНОЕ МЕНЮ*", parse_mode='Markdown', reply_markup=get_main_keyboard())

def main():
    load_data()
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_game))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("🚀 STARROCKET ЗАПУЩЕН!")
    app.run_polling()

if __name__ == '__main__':
    main()
