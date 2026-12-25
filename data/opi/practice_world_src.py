# 말하기 시험 실전연습 — 화면 언어가 한국어가 아닌 학습자용(사용자 2026-12-25 「나라를 고르게 하기」).
# practice_src.py 의 17개 주제 가운데 한국을 기준으로 쓴 8개를 이것으로 바꿔 보여 준다(한국어 화면은 그대로).
# 칸의 보기에 COUNTRY = 나라 고르기, CITY = 고른 나라의 도시. 'other' 가 붙은 칸은 직접 쓸 수도 있다.
# 대만·홍콩·마카오도 있으므로 「나라」라고 못 박는 문장(đất nước)을 쓰지 않는다.
# exec 전에 practice_src.py 를 먼저 읽어 AGE·JOB 같은 공통 보기를 함께 쓴다(tools/build_opi_practice_vi.py).
COUNTRY, CITY = 'countries', 'cities'
W = []
def world(replace, id, title, q_vi, q_ko, slots, basic, up):
    g = next(t['group'] for t in T if t['id'] == replace)
    W.append(dict(replace=replace, id=id, group=g, title=title, q={'vi': q_vi, 'ko': q_ko}, slots=[dict(id=s[0], ask=s[1], options=s[2], other=len(s) > 3) for s in slots], basic=basic, upgraded=up))
def base(tid):
    return next(t for t in T if t['id'] == tid)
def swap(tid, slots=None, lines=None, add=()):
    """원래 주제에서 칸의 보기와 몇 문장만 바꾼다."""
    b = base(tid); slots = slots or {}; lines = lines or {}
    ss = list(add) + [slots.get(s['id'], (s['id'], s['ask'], s['options'])) for s in b['slots']]
    f = lambda L: [lines.get(vi, (vi, ko)) for vi, ko in L]
    assert all(any(k == vi for vi, _ in b['basic'] + b['upgraded']) for k in lines), tid
    world(tid, tid, b['title'], b['q']['vi'], b['q']['ko'], ss, f(b['basic']), f(b['upgraded']))

C_FROM = ('country', '어느 나라·지역에서 왔나요?', COUNTRY, 'other')
C_LIVE = ('country', '어느 나라·지역에 사나요?', COUNTRY, 'other')

swap('intro', {'city': ('city', '어느 도시에 사나요?', CITY, 'other')},
     {'Tôi sinh ra và lớn lên ở Hàn Quốc, hiện nay tôi đang sống ở {city}.': ('Tôi đến từ {country}, hiện nay tôi đang sống ở {city}.', '저는 {country}에서 왔고, 지금은 {city}에 살고 있습니다.')},
     add=[C_FROM])
swap('home', {'city': ('city', '어느 도시에 사나요?', CITY, 'other')}, add=[C_LIVE])
swap('work', {}, {'Hiện nay tôi đang làm việc cho {co} ở Hàn Quốc.': ('Hiện nay tôi đang làm việc cho {co} ở {country}.', '지금 저는 {country}에 있는 {co}에서 일하고 있습니다.')},
     add=[('country', '어느 나라·지역에서 일하나요?', COUNTRY, 'other')])
swap('trip', {'place': ('place', '어디로 갔나요?', O(('다낭', 'Đà Nẵng'), ('하노이', 'Hà Nội'), ('호찌민시', 'Thành phố Hồ Chí Minh'), ('태국', 'Thái Lan'), ('일본', 'Nhật Bản'), ('프랑스', 'Pháp')), 'other')})
WEATHER = [('사계절이 뚜렷함', 'có bốn mùa rõ rệt', {'다': '사계절이 뚜렷합니다'}), ('여름에 덥고 겨울에 추움', 'mùa hè nóng, mùa đông lạnh', {'다': '여름에는 덥고 겨울에는 춥습니다'}),
           ('일 년 내내 따뜻한 편', 'khá ấm áp quanh năm', {'다': '일 년 내내 따뜻한 편입니다'}), ('일 년 내내 더움', 'nóng quanh năm', {'다': '일 년 내내 덥습니다'}),
           ('비 오는 철과 마른 철이 있음', 'có mùa mưa và mùa khô', {'다': '비가 오는 철과 마른 철이 있습니다'}), ('겨울이 길고 추움', 'có mùa đông dài và lạnh', {'다': '겨울이 길고 춥습니다'})]
swap('hometown', {'kind': ('kind', '어떤 곳인가요?', O(('큰 도시', 'một thành phố lớn'), ('작은 도시', 'một thành phố nhỏ'), ('바닷가 도시', 'một thành phố ven biển'), ('시골 마을', 'một vùng quê yên bình'), ('조용한 동네', 'một khu dân cư yên tĩnh'))),
                  'town': ('town', '고향이 어디인가요?', CITY, 'other'), 'weather': ('weather', '날씨는 어떤가요?', WEATHER),
                  'famous': ('famous', '무엇으로 유명한가요?', O(('맛있는 음식', 'đồ ăn ngon'), ('아름다운 바다', 'biển đẹp'), ('오래된 건물', 'những tòa nhà cổ'), ('아름다운 산', 'núi đẹp'))),
                  'visit': ('visit', '얼마나 자주 가나요?', O(('명절마다', 'vào mỗi dịp lễ'), ('한 달에 한 번', 'mỗi tháng một lần'), ('일 년에 한두 번', 'một hai lần một năm')))},
     {'Tôi sinh ra và lớn lên ở {town}, {kind} của Hàn Quốc.': ('Tôi sinh ra và lớn lên ở {town}, {kind} của {country}.', '저는 {country}의 {kind}인 {town}에서 태어나고 자랐습니다.')},
     add=[C_FROM])
swap('cooking', {'dish': ('dish', '가장 잘 만드는 음식은 무엇인가요?', O(('볶음밥', 'cơm chiên'), ('카레', 'cà ri'), ('파스타', 'mì Ý'), ('수프', 'món súp'), ('샐러드', 'món salad'), ('닭고기 요리', 'món gà')), 'other')})
swap('biztrip', {'place': ('place', '최근에 어디로 갔나요?', O(('베트남', 'Việt Nam'), ('일본', 'Nhật Bản'), ('미국', 'Mỹ'), ('싱가포르', 'Singapore'), ('태국', 'Thái Lan'), ('독일', 'Đức')), 'other')})

world('korea', 'mycountry', '내가 온 곳 소개', 'Anh/chị hãy giới thiệu về nơi mình sinh ra và lớn lên cho người chưa từng đến.', '아직 와 본 적이 없는 사람에게 내가 태어나고 자란 곳을 소개해 주세요.',
  [C_FROM, ('weather', '날씨는 어떤가요?', WEATHER),
   ('place', '어디를 추천하고 싶나요?', O(('오래된 거리', 'những khu phố cổ'), ('바닷가', 'các bãi biển'), ('산과 숲', 'vùng núi và rừng'), ('박물관', 'các viện bảo tàng'), ('야시장', 'các khu chợ đêm'), ('국립 공원', 'các vườn quốc gia')), 'other'),
   ('food', '어떤 음식을 권하고 싶나요?', O(('밥 요리', 'các món cơm'), ('국수 요리', 'các món mì'), ('빵과 치즈', 'bánh mì và phô mai'), ('고기 요리', 'các món thịt'), ('해산물 요리', 'các món hải sản'), ('단 음식', 'các món ngọt')), 'other'),
   ('trait', '좋은 점은 무엇인가요?', O(('친절한 사람들', 'người dân thân thiện'), ('편리한 교통', 'giao thông tiện lợi'), ('아름다운 자연', 'thiên nhiên tươi đẹp'), ('다양한 문화', 'nền văn hóa đa dạng'), ('오래된 역사', 'lịch sử lâu đời')))],
  [('Tôi đến từ {country}.', '저는 {country}에서 왔습니다.'),
   ('Ở đó {weather}.', '그곳의 날씨는 {weather:다}.'),
   ('Nếu đến {country}, bạn nên đi thăm {place}.', '{country}에 오면 {place}[을/를] 꼭 가 보세요.'),
   ('Bạn cũng nên ăn thử {food}.', '{food}도 꼭 먹어 보세요.'),
   ('{country} nổi tiếng về {trait}.', '{country}[은/는] {trait}[으로/로] 유명합니다.')],
  [('Tôi đến từ {country}, một nơi rất đáng để đến thăm.', '저는 {country}에서 왔는데, 꼭 한번 가 볼 만한 곳입니다.'),
   ('Về thời tiết, quê tôi {weather}.', '날씨를 말하자면, 제 고향은 {weather:다}.'),
   ('Nếu bạn đến {country} lần đầu, tôi muốn giới thiệu {place}.', '{country}에 처음 오신다면 {place}[을/를] 소개하고 싶습니다.'),
   ('Về ẩm thực, bạn nhất định phải thử {food}.', '음식으로는 {food}[을/를] 꼭 드셔 보셔야 합니다.'),
   ('Điều người nước ngoài thường khen về {country} là {trait}.', '외국인들이 {country}에 대해 자주 칭찬하는 것은 {trait}입니다.'),
   ('Tôi hy vọng một ngày nào đó được đón bạn ở {country}.', '언젠가 {country}에서 맞이할 수 있기를 바랍니다.')])

# (한국어, 베트남어, 먼저 보일 화면 언어, 도시 — 로마자 그대로, 베트남어 이름이 따로 있으면 '로마자=베트남어')
COUNTRIES = [
 ('미국', 'Mỹ', 'en es', 'New York, Los Angeles, Chicago, Houston, Seattle'), ('캐나다', 'Canada', 'en fr', 'Toronto, Vancouver, Montreal, Calgary'),
 ('영국', 'Anh', 'en', 'London, Manchester, Birmingham, Edinburgh'), ('아일랜드', 'Ireland', 'en', 'Dublin, Cork, Galway'),
 ('호주', 'Úc', 'en', 'Sydney, Melbourne, Brisbane, Perth'), ('뉴질랜드', 'New Zealand', 'en', 'Auckland, Wellington, Christchurch'),
 ('일본', 'Nhật Bản', 'ja', 'Tokyo, Osaka, Nagoya, Fukuoka, Sapporo'),
 ('대만', 'Đài Loan', 'zh-Hant', 'Taipei=Đài Bắc, Taichung=Đài Trung, Tainan=Đài Nam, Kaohsiung=Cao Hùng'), ('홍콩', 'Hồng Kông', 'zh-Hant en', 'Kowloon=Cửu Long, Sha Tin=Sa Điền, Tsuen Wan=Thuyên Loan'), ('마카오', 'Ma Cao', 'zh-Hant pt', 'Taipa, Coloane'),
 ('중국', 'Trung Quốc', 'zh-Hans', 'Beijing=Bắc Kinh, Shanghai=Thượng Hải, Guangzhou=Quảng Châu, Shenzhen=Thâm Quyến, Chengdu=Thành Đô'),
 ('한국', 'Hàn Quốc', '', 'Seoul, Busan, Incheon, Daegu'), ('몽골', 'Mông Cổ', 'mn', 'Ulaanbaatar, Darkhan, Erdenet'),
 ('태국', 'Thái Lan', 'th', 'Bangkok, Chiang Mai, Phuket, Khon Kaen'), ('인도네시아', 'Indonesia', 'id', 'Jakarta, Surabaya, Bandung, Medan, Denpasar'),
 ('말레이시아', 'Malaysia', 'ms', 'Kuala Lumpur, Penang, Johor Bahru, Kota Kinabalu'), ('싱가포르', 'Singapore', 'en ms zh-Hans', 'Jurong, Tampines, Woodlands, Bedok'), ('브루나이', 'Brunei', 'ms', 'Bandar Seri Begawan'),
 ('필리핀', 'Philippines', 'fil en', 'Manila, Cebu, Davao, Baguio'), ('미얀마', 'Myanmar', 'my', 'Yangon, Mandalay, Naypyidaw'), ('캄보디아', 'Campuchia', 'km', 'Phnom Penh=Phnôm Pênh, Siem Reap=Xiêm Riệp, Battambang'),
 ('라오스', 'Lào', 'lo', 'Vientiane=Viêng Chăn, Luang Prabang, Savannakhet, Pakse'), ('동티모르', 'Đông Timor', 'pt', 'Dili'), ('인도', 'Ấn Độ', 'hi en', 'Delhi, Mumbai, Bengaluru, Chennai, Kolkata'),
 ('우즈베키스탄', 'Uzbekistan', 'uz ru', 'Tashkent, Samarkand, Bukhara, Namangan'), ('카자흐스탄', 'Kazakhstan', 'kk ru', 'Almaty, Astana, Shymkent'),
 ('러시아', 'Nga', 'ru', 'Moscow=Mát-xcơ-va, Saint Petersburg, Vladivostok, Kazan'), ('튀르키예', 'Thổ Nhĩ Kỳ', 'tr', 'Istanbul, Ankara, Izmir'),
 ('이란', 'Iran', 'fa', 'Tehran, Isfahan, Shiraz, Mashhad'), ('이집트', 'Ai Cập', 'ar', 'Cairo, Alexandria, Giza'), ('사우디아라비아', 'Ả Rập Xê Út', 'ar', 'Riyadh, Jeddah, Dammam'), ('아랍에미리트', 'UAE', 'ar en', 'Dubai, Abu Dhabi'),
 ('독일', 'Đức', 'de', 'Berlin, Munich, Hamburg, Frankfurt, Cologne'), ('오스트리아', 'Áo', 'de', 'Vienna=Viên, Salzburg, Graz'), ('스위스', 'Thụy Sĩ', 'de fr it', 'Zurich, Geneva, Bern'),
 ('프랑스', 'Pháp', 'fr', 'Paris, Lyon, Marseille, Toulouse'), ('벨기에', 'Bỉ', 'fr nl', 'Brussels, Antwerp, Ghent'), ('네덜란드', 'Hà Lan', 'nl', 'Amsterdam, Rotterdam, Utrecht, The Hague=La Hay'),
 ('이탈리아', 'Ý', 'it', 'Rome, Milan, Naples, Turin'), ('스페인', 'Tây Ban Nha', 'es', 'Madrid, Barcelona, Valencia, Seville'), ('포르투갈', 'Bồ Đào Nha', 'pt', 'Lisbon, Porto, Braga'),
 ('폴란드', 'Ba Lan', 'pl', 'Warsaw=Vác-sa-va, Krakow, Gdansk, Wroclaw'), ('헝가리', 'Hungary', 'hu', 'Budapest, Debrecen, Szeged'), ('그리스', 'Hy Lạp', 'el', 'Athens, Thessaloniki, Patras'), ('키프로스', 'Síp', 'el tr', 'Nicosia, Limassol'),
 ('멕시코', 'Mexico', 'es', 'Mexico City, Guadalajara, Monterrey'), ('브라질', 'Brazil', 'pt', 'Sao Paulo, Rio de Janeiro, Brasilia, Salvador'),
 ('아르헨티나', 'Argentina', 'es', 'Buenos Aires, Cordoba, Rosario'), ('콜롬비아', 'Colombia', 'es', 'Bogota, Medellin, Cali'), ('칠레', 'Chile', 'es', 'Santiago, Valparaiso, Concepcion'), ('페루', 'Peru', 'es', 'Lima, Cusco, Arequipa'),
 ('에콰도르', 'Ecuador', 'es', 'Quito, Guayaquil, Cuenca'), ('볼리비아', 'Bolivia', 'es', 'La Paz, Santa Cruz, Cochabamba'), ('파라과이', 'Paraguay', 'es', 'Asuncion, Encarnacion'), ('우루과이', 'Uruguay', 'es', 'Montevideo, Salto'), ('베네수엘라', 'Venezuela', 'es', 'Caracas, Maracaibo, Valencia'),
]
