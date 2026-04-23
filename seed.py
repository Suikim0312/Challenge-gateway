import asyncio
import uuid
from datetime import datetime, timedelta
from app.db.session import AsyncSessionLocal
from app.models.competition import Competition
from sqlalchemy import text

async def seed():
    # Use timezone-aware datetime in UTC
    from datetime import timezone
    now = datetime.now(timezone.utc)
    
    comps = [
        {
            "title": "2026 Ғаламдық AI хакатоны",
            "slug": "global-ai-hackathon-2026-kz",
            "description": "Нақты экономика секторы үшін 48 сағат ішінде инновациялық ЖИ шешімдерін жасаңыз.",
            "short_description": "Жасанды интеллект бойынша ең ірі хакатон.",
            "format": "online",
            "difficulty_level": "Қиын",
            "country": "Бүкіл әлем",
            "prize_info": "$50,000",
            "status": "published",
            "start_date": now + timedelta(days=10),
            "end_date": now + timedelta(days=12),
            "registration_deadline": now + timedelta(days=5)
        },
        {
            "title": "VK Cup: Бағдарламалау олимпиадасы",
            "slug": "vk-cup-2026-kz",
            "description": "VK ұйымдастыратын спорттық бағдарламалау бойынша жыл сайынғы чемпионат.",
            "short_description": "Кәсіпқойларға арналған алгоритмдік бағдарламалау.",
            "format": "hybrid",
            "difficulty_level": "Сарапшы",
            "country": "Ресей",
            "city": "Мәскеу",
            "prize_info": "4 000 000 RUB",
            "status": "published",
            "start_date": now + timedelta(days=30),
            "end_date": now + timedelta(days=35),
            "registration_deadline": now + timedelta(days=20)
        },
        {
            "title": "FinTech Startup Battle",
            "slug": "fintech-startup-battle-26-kz",
            "description": "Қаржылық технологиялар стартаптарының шайқасы. Өз өніміңізді жетекші инвесторларға ұсыныңыз.",
            "short_description": "Қаржы саласындағы стартаптар питчингі.",
            "format": "offline",
            "difficulty_level": "Орташа",
            "country": "Ұлыбритания",
            "city": "Лондон",
            "prize_info": "Тұқымдық инвестиция",
            "status": "published",
            "start_date": now + timedelta(days=45),
            "end_date": now + timedelta(days=46),
            "registration_deadline": now + timedelta(days=40)
        },
        {
            "title": "Yandex Backend Challenge",
            "slug": "yandex-backend-challenge-kz",
            "description": "Жоғары жүктемелі жүйелерді жобалау бойынша 5 күрделі есепті шешіңіз.",
            "short_description": "Бэкенд-әзірлеу бойынша байқау.",
            "format": "online",
            "difficulty_level": "Қиын",
            "country": "Ресей",
            "prize_info": "Yandex-те Fast-track",
            "status": "published",
            "start_date": now + timedelta(days=5),
            "end_date": now + timedelta(days=7),
            "registration_deadline": now + timedelta(days=1)
        },
        {
            "title": "GreenTech Innovation Challenge",
            "slug": "greentech-innovation-kz",
            "description": "Көміртегі ізін азайту технологияларын әзірлеу.",
            "short_description": "Экологиялық АТ-хакатон.",
            "format": "hybrid",
            "difficulty_level": "Орташа",
            "country": "Германия",
            "city": "Берлин",
            "prize_info": "€20,000",
            "status": "published",
            "start_date": now + timedelta(days=60),
            "end_date": now + timedelta(days=62),
            "registration_deadline": now + timedelta(days=50)
        },
        {
            "title": "CyberSecurity CTF 2026",
            "slug": "cybersec-ctf-2026-kz",
            "description": "Ақпараттық қауіпсіздік мамандарына арналған Capture The Flag жарысы.",
            "short_description": "Киберқауіпсіздік (CTF) жарыстары.",
            "format": "online",
            "difficulty_level": "Қиын",
            "country": "Бүкіл әлем",
            "prize_info": "$10,000",
            "status": "published",
            "start_date": now + timedelta(days=15),
            "end_date": now + timedelta(days=16),
            "registration_deadline": now + timedelta(days=14)
        },
        {
            "title": "GameDev Weekend Hack",
            "slug": "gamedev-weekend-kz",
            "description": "72 сағат ішінде берілген тақырыпқа инди-ойын жасаңыз.",
            "short_description": "Ойын әзірлеу хакатоны.",
            "format": "online",
            "difficulty_level": "Бастаушы",
            "country": "Бүкіл әлем",
            "prize_info": "Баспагерлік келісім-шарт",
            "status": "published",
            "start_date": now + timedelta(days=20),
            "end_date": now + timedelta(days=23),
            "registration_deadline": now + timedelta(days=19)
        },
        {
            "title": "NASA ұсынған Space Apps Challenge",
            "slug": "space-apps-challenge-kz",
            "description": "Жердегі және ғарыштағы мәселелерді шешу үшін NASA-ның ашық деректерін пайдаланыңыз.",
            "short_description": "Халықаралық ғарыш хакатоны.",
            "format": "hybrid",
            "difficulty_level": "Орташа",
            "country": "АҚШ",
            "prize_info": "Зымыран ұшыруға сапар",
            "status": "published",
            "start_date": now + timedelta(days=90),
            "end_date": now + timedelta(days=92),
            "registration_deadline": now + timedelta(days=80)
        },
        {
            "title": "Mobile UI/UX Design Contest",
            "slug": "mobile-uiux-contest-kz",
            "description": "Жаңа мобильді банк үшін ең жақсы интерфейс жобалаңыз.",
            "short_description": "Интерфейс дизайнерлеріне арналған байқау.",
            "format": "online",
            "difficulty_level": "Орташа",
            "country": "Бүкіл әлем",
            "prize_info": "$5,000 + Macbook Pro",
            "status": "published",
            "start_date": now + timedelta(days=25),
            "end_date": now + timedelta(days=35),
            "registration_deadline": now + timedelta(days=20)
        },
        {
            "title": "Quantum Computing Hackathon",
            "slug": "quantum-computing-hack-kz",
            "description": "Qiskit көмегімен кванттық алгоритмдер жазыңыз.",
            "short_description": "Кванттық есептеулер бойынша алғашқы хакатон.",
            "format": "offline",
            "difficulty_level": "Сарапшы",
            "country": "Швейцария",
            "city": "Женева",
            "prize_info": "€15,000",
            "status": "published",
            "start_date": now + timedelta(days=120),
            "end_date": now + timedelta(days=122),
            "registration_deadline": now + timedelta(days=100)
        },
        {
            "title": "EdTech Solutions for Schools",
            "slug": "edtech-solutions-kz",
            "description": "Мектеп оқушыларына арналған білім беру технологияларын дамыту.",
            "short_description": "Білім беру технологияларының хакатоны.",
            "format": "online",
            "difficulty_level": "Бастаушы",
            "country": "ТМД",
            "prize_info": "$3,000",
            "status": "published",
            "start_date": now + timedelta(days=8),
            "end_date": now + timedelta(days=10),
            "registration_deadline": now + timedelta(days=5)
        },
        {
            "title": "Data Science Kaggle Masters",
            "slug": "ds-kaggle-masters-kz",
            "description": "Машиналық оқыту жарысы: клиенттердің кетуін болжау.",
            "short_description": "Kaggle платформасындағы ML байқауы.",
            "format": "online",
            "difficulty_level": "Қиын",
            "country": "Бүкіл әлем",
            "prize_info": "$25,000",
            "status": "published",
            "start_date": now + timedelta(days=1),
            "end_date": now + timedelta(days=60),
            "registration_deadline": now + timedelta(days=10)
        },
        {
            "title": "IoT Smart Home Challenge",
            "slug": "iot-smart-home-kz",
            "description": "Ақылды үй жүйелері үшін микроконтроллерлерді бағдарламалау.",
            "short_description": "Заттар интернеті (IoT) хакатоны.",
            "format": "offline",
            "difficulty_level": "Орташа",
            "country": "Қытай",
            "city": "Шэньчжэнь",
            "prize_info": "Hardware Kits + $10,000",
            "status": "published",
            "start_date": now + timedelta(days=40),
            "end_date": now + timedelta(days=42),
            "registration_deadline": now + timedelta(days=35)
        },
        {
            "title": "Web3 & Blockchain Buildathon",
            "slug": "web3-blockchain-build-kz",
            "description": "Ethereum желісінде орталықсыздандырылған қосымшалар (dApps) жасаңыз.",
            "short_description": "Блокчейн хакатоны (DeFi & NFT).",
            "format": "online",
            "difficulty_level": "Қиын",
            "country": "Бүкіл әлем",
            "prize_info": "50 ETH",
            "status": "published",
            "start_date": now + timedelta(days=50),
            "end_date": now + timedelta(days=60),
            "registration_deadline": now + timedelta(days=45)
        },
        {
            "title": "Студенттік алгоритмдер олимпиадасы",
            "slug": "student-algo-olympiad-kz",
            "description": "ACM ICPC форматындағы студенттерге арналған классикалық бағдарламалау олимпиадасы.",
            "short_description": "Студенттерге арналған ICPC олимпиадасы.",
            "format": "offline",
            "difficulty_level": "Қиын",
            "country": "Ресей",
            "city": "Санкт-Петербург",
            "prize_info": "Медальдар мен дипломдар",
            "status": "published",
            "start_date": now + timedelta(days=70),
            "end_date": now + timedelta(days=71),
            "registration_deadline": now + timedelta(days=60)
        }
    ]

    async with AsyncSessionLocal() as db:
        await db.execute(text("DELETE FROM favorites"))
        await db.execute(text("DELETE FROM competitions"))
        for comp_data in comps:
            db.add(Competition(**comp_data))
        await db.commit()

if __name__ == "__main__":
    asyncio.run(seed())
