from django.shortcuts import render

TOURS = [
    {"id": 1, "title": "Шарын каньонына саяхат", "region": "Алматы облысы", "days": 1, "price": 18000, "spots": 8, "image": "img/photos/charyn.jpg", "alt": "Шарын каньонының қызыл жартастары", "tag": "Хит", "description": "Қызыл жартастар мен ерекше табиғатты бір күнде тамашалаңыз."},
    {"id": 2, "title": "Көлсай көлдері", "region": "Алматы облысы", "days": 2, "price": 42000, "spots": 5, "image": "img/photos/kolsai.jpg", "alt": "Таулар арасындағы көгілдір көл", "tag": "Танымал", "description": "Тау көлдерінің тыныштығы мен таза ауасын сезініңіз."},
    {"id": 3, "title": "Қайыңды көлі", "region": "Алматы облысы", "days": 1, "price": 25000, "spots": 4, "image": "img/photos/kaindy.jpg", "alt": "Қайыңды көлінен шығып тұрған ағаш діңдері", "tag": "Weekend", "description": "Су астындағы орманымен танымал ғажайып көл."},
    {"id": 4, "title": "Алтын-Емел ұлттық паркі", "region": "Жетісу облысы", "days": 2, "price": 56000, "spots": 10, "image": "img/photos/charyn.jpg", "alt": "Алтын-Емел даласы мен құмды төбелер", "tag": "Шытырман", "description": "Әншіқұм мен кең даланың көрінісін ашыңыз."},
    {"id": 5, "title": "Үлкен Алматы көлі", "region": "Алматы қаласы", "days": 1, "price": 15000, "spots": 12, "image": "img/photos/mountain-lake.jpg", "alt": "Үлкен Алматы көлінің тау көрінісі", "tag": "Жақын", "description": "Қалаға жақын орналасқан әсем тау көлі."},
    {"id": 6, "title": "Түркістанға саяхат", "region": "Түркістан облысы", "days": 2, "price": 48000, "spots": 6, "image": "img/photos/mountain-lake.jpg", "alt": "Түркістандағы тарихи кесене", "tag": "Мәдениет", "description": "Қазақстанның тарихи орындарымен танысыңыз."},
    {"id": 7, "title": "Бозжыра шатқалы", "region": "Маңғыстау облысы", "days": 3, "price": 89000, "spots": 7, "image": "img/photos/charyn.jpg", "alt": "Бозжыраның ақ жартасты шыңдары", "tag": "Экспедиция", "description": "Маңғыстаудың ерекше ландшафттарын зерттеңіз."},
    {"id": 8, "title": "Бурабай демалысы", "region": "Ақмола облысы", "days": 2, "price": 39000, "spots": 9, "image": "img/photos/kolsai.jpg", "alt": "Бурабай көлінің орманды жағалауы", "tag": "Отбасылық", "description": "Көл, қарағайлы орман және жайлы демалыс."},
    {"id": 9, "title": "Қатонқарағай бағыты", "region": "Шығыс Қазақстан", "days": 4, "price": 115000, "spots": 3, "image": "img/photos/mountain-lake.jpg", "alt": "Алтай тауларының жасыл алқабы", "tag": "Табиғат", "description": "Алтайдың көркем табиғатына төрт күндік сапар."},
]

def home(request):
    return render(request, "pages/home.html", {"featured_tours": TOURS[:3]})

def tour_list(request):
    return render(request, "pages/tours.html", {"tours": TOURS})
