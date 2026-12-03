# 말하기 시험 실전연습 원고 — 질문(시험관) · 한국어로 묻는 칸 · 기본/업그레이드 답안 틀. tools/build_opi_practice_vi.py 가 앱 자료로 만든다.
# 칸: (id, 한국어 질문, 보기) — 보기 = [(고를 때 보이는 말, 베트남어, {꼴: 한국어})…]. 보기가 None 이면 직접 입력(이름처럼 그대로 들어가는 말).
# 베트남어 틀의 {id} 자리에 고른 베트남어가 들어간다.
# 한국어 틀: {id} = 고를 때 보이는 말, {id:꼴} = 그 보기의 그 꼴(문장에 맞게 활용한 말). 바로 뒤 [이/가]·[은/는]·[을/를]·[과/와]·[으로/로] 는 앞말 받침에 맞춰 고른다.
T = []
def topic(id, group, title, q_vi, q_ko, slots, basic, up):
    T.append(dict(id=id, group=group, title=title, q={'vi': q_vi, 'ko': q_ko}, slots=[dict(id=a, ask=b, options=c) for a, b, c in slots], basic=basic, upgraded=up))
def O(*rows):   # 꼴이 없는 보기
    return [(a, b, {}) for a, b in rows]

AGE = O(('20대 초반', 'ngoài hai mươi tuổi'), ('20대 후반', 'gần ba mươi tuổi'), ('30대', 'ngoài ba mươi tuổi'), ('40대', 'ngoài bốn mươi tuổi'), ('50대', 'ngoài năm mươi tuổi'))
JOB = O(('회사원', 'nhân viên văn phòng'), ('대학생', 'sinh viên'), ('교사', 'giáo viên'), ('공무원', 'công chức'), ('엔지니어', 'kỹ sư'), ('자영업자', 'người kinh doanh tự do'), ('주부', 'nội trợ'))
CITY = O(('서울', 'Seoul'), ('부산', 'Busan'), ('인천', 'Incheon'), ('대구', 'Daegu'), ('대전', 'Daejeon'), ('광주', 'Gwangju'), ('경기도', 'tỉnh Gyeonggi'))
CHAR = [('밝은 사람', 'vui vẻ', {'한': '밝은'}), ('차분한 사람', 'điềm tĩnh', {'한': '차분한'}), ('꼼꼼한 사람', 'cẩn thận', {'한': '꼼꼼한'}), ('활발한 사람', 'năng động', {'한': '활발한'}), ('말수가 적은 사람', 'ít nói', {'한': '말수가 적은'})]
HOBBY = [('영화 보기', 'xem phim', {'을': '영화를 보는', '고': '영화를 보는'}), ('음악 듣기', 'nghe nhạc', {'을': '음악을 듣는'}), ('운동하기', 'tập thể dục', {'을': '운동을 하는'}), ('요리하기', 'nấu ăn', {'을': '요리를 하는'}),
         ('책 읽기', 'đọc sách', {'을': '책을 읽는'}), ('여행하기', 'đi du lịch', {'을': '여행을 다니는'}), ('사진 찍기', 'chụp ảnh', {'을': '사진을 찍는'})]
FREQ = O(('매일', 'mỗi ngày'), ('일주일에 한두 번', 'một hai lần một tuần'), ('주말마다', 'vào mỗi cuối tuần'), ('한 달에 한두 번', 'một hai lần một tháng'))
WHO = O(('혼자', 'một mình'), ('친구와', 'với bạn bè'), ('가족과', 'với gia đình'), ('동료와', 'với đồng nghiệp'))

topic('intro', '나와 주변', '자기소개', 'Anh/chị hãy giới thiệu về bản thân.', '자기소개를 해 주세요.',
  [('name', '이름이 무엇인가요? (로마자로)', None), ('age', '나이대가 어떻게 되나요?', AGE), ('job', '무슨 일을 하나요?', JOB), ('city', '어디에 사나요?', CITY), ('char', '어떤 성격인가요?', CHAR), ('hobby', '취미가 무엇인가요?', HOBBY)],
  [('Xin chào. Tôi tên là {name}.', '안녕하세요. 제 이름은 {name}입니다.'),
   ('Tôi là {job}.', '저는 {job}입니다.'),
   ('Hiện nay tôi sống ở {city}.', '지금은 {city}에 살고 있습니다.'),
   ('Sở thích của tôi là {hobby}.', '제 취미는 {hobby:을} 것입니다.'),
   ('Rất vui được nói chuyện hôm nay.', '오늘 이야기를 나누게 되어 반갑습니다.')],
  [('Xin chào. Tôi xin tự giới thiệu, tôi tên là {name}.', '안녕하세요. 제 소개를 하겠습니다. 제 이름은 {name}입니다.'),
   ('Năm nay tôi {age} và đang làm {job}.', '저는 올해 {age}이고, {job}[으로/로] 일하고 있습니다.'),
   ('Tôi sinh ra và lớn lên ở Hàn Quốc, hiện nay tôi đang sống ở {city}.', '저는 한국에서 태어나고 자랐으며, 지금은 {city}에 살고 있습니다.'),
   ('Mọi người thường nói tôi là người {char}.', '사람들은 보통 저를 {char:한} 사람이라고 말합니다.'),
   ('Khi có thời gian rảnh, tôi thường {hobby} vì việc đó giúp tôi giảm căng thẳng.', '시간이 날 때는 보통 {hobby:을} 편인데, 그러면 스트레스가 풀리기 때문입니다.'),
   ('Tôi đang học tiếng Việt vì muốn hiểu thêm về đất nước và con người Việt Nam.', '베트남이라는 나라와 베트남 사람들을 더 잘 알고 싶어서 베트남어를 배우고 있습니다.')])

FAM = [('부모님과 저', 'bố mẹ và tôi', {}), ('부모님, 형제, 그리고 저', 'bố mẹ, anh chị em và tôi', {}), ('아내와 저', 'vợ tôi và tôi', {}), ('남편과 저', 'chồng tôi và tôi', {}),
       ('아내, 아이, 그리고 저', 'vợ tôi, con tôi và tôi', {}), ('남편, 아이, 그리고 저', 'chồng tôi, con tôi và tôi', {})]
CLOSE = O(('어머니', 'mẹ tôi'), ('아버지', 'bố tôi'), ('언니(누나)', 'chị gái tôi'), ('형(오빠)', 'anh trai tôi'), ('동생', 'em tôi'), ('아내', 'vợ tôi'), ('남편', 'chồng tôi'))
FCHAR = [('다정한 사람', 'hiền và ấm áp', {'한': '다정한'}), ('유쾌한 사람', 'vui tính', {'한': '유쾌한'}), ('부지런한 사람', 'chăm chỉ', {'한': '부지런한'}), ('엄격하지만 정이 많은 사람', 'nghiêm nhưng rất tình cảm', {'한': '엄격하지만 정이 많은'})]
ACT = [('같이 저녁 먹기', 'ăn tối cùng nhau', {'다': '같이 저녁을 먹습니다', '려고': '같이 저녁을 먹으려고'}), ('같이 여행 가기', 'đi du lịch cùng nhau', {'다': '같이 여행을 갑니다', '려고': '같이 여행을 가려고'}),
       ('같이 영화 보기', 'xem phim cùng nhau', {'다': '같이 영화를 봅니다', '려고': '같이 영화를 보려고'}), ('같이 산책하기', 'đi dạo cùng nhau', {'다': '같이 산책을 합니다', '려고': '같이 산책을 하려고'})]
topic('family', '나와 주변', '가족', 'Anh/chị hãy nói về gia đình của mình.', '가족에 대해 말해 주세요.',
  [('n', '가족이 모두 몇 명인가요?', O(('두 명', 'hai'), ('세 명', 'ba'), ('네 명', 'bốn'), ('다섯 명', 'năm'))), ('who', '가족이 누구누구인가요?', FAM), ('close', '누구와 가장 가까운가요?', CLOSE),
   ('char', '그분은 어떤 사람인가요?', FCHAR), ('act', '가족과 주로 무엇을 하나요?', ACT)],
  [('Gia đình tôi có {n} người.', '우리 가족은 모두 {n}입니다.'),
   ('Đó là {who}.', '{who}입니다.'),
   ('Tôi thân nhất với {close}.', '저는 {close}[과/와] 가장 가깝습니다.'),
   ('Cuối tuần, gia đình tôi thường {act}.', '주말에 우리 가족은 보통 {act:다}.'),
   ('Tôi rất yêu gia đình tôi.', '저는 우리 가족을 아주 사랑합니다.')],
  [('Gia đình tôi không đông lắm, chỉ có {n} người thôi.', '우리 가족은 많지 않아서 모두 {n}뿐입니다.'),
   ('Gia đình tôi gồm có {who}.', '우리 가족은 {who}입니다.'),
   ('Trong gia đình, tôi thân nhất với {close} vì chúng tôi nói chuyện với nhau rất nhiều.', '가족 중에서 저는 {close}[과/와] 가장 가까운데, 서로 이야기를 아주 많이 나누기 때문입니다.'),
   ('{close} là người {char}, nên tôi học được nhiều điều.', '{close}[은/는] {char:한} 분이라서 제가 배우는 점이 많습니다.'),
   ('Dù ai cũng bận, cuối tuần gia đình tôi vẫn cố gắng {act}.', '다들 바쁘지만 주말에는 우리 가족이 {act:려고} 노력합니다.'),
   ('Đối với tôi, gia đình là điều quan trọng nhất.', '저에게는 가족이 가장 소중합니다.')])

NEAR = O(('공원', 'công viên'), ('지하철역', 'ga tàu điện ngầm'), ('시장', 'chợ'), ('큰 마트', 'siêu thị lớn'), ('카페 여러 곳', 'nhiều quán cà phê'))
GOOD = [('조용함', 'yên tĩnh', {'해서': '조용해서', '다': '조용하다'}), ('편한 교통', 'giao thông thuận tiện', {'해서': '교통이 편해서', '다': '교통이 편하다'}),
        ('맑은 공기', 'không khí trong lành', {'해서': '공기가 맑아서', '다': '공기가 맑다'}), ('편리한 생활', 'tiện nghi', {'해서': '살기에 편리해서', '다': '살기에 편리하다'})]
topic('home', '나와 주변', '사는 곳', 'Anh/chị hãy miêu tả nơi anh/chị đang sống.', '지금 사는 곳을 묘사해 주세요.',
  [('city', '어디에 사나요?', CITY), ('type', '어떤 집에 사나요?', O(('아파트', 'căn hộ chung cư'), ('단독주택', 'nhà riêng'), ('원룸', 'phòng trọ một phòng'), ('기숙사', 'ký túc xá'))),
   ('rooms', '침실이 몇 개인가요?', O(('한 개', 'một'), ('두 개', 'hai'), ('세 개', 'ba'))), ('near', '집 근처에 무엇이 있나요?', NEAR), ('good', '어떤 점이 좋은가요?', GOOD)],
  [('Tôi sống ở {city}.', '저는 {city}에 삽니다.'),
   ('Nhà tôi là {type}.', '우리 집은 {type}입니다.'),
   ('Nhà tôi có {rooms} phòng ngủ.', '우리 집에는 침실이 {rooms} 있습니다.'),
   ('Gần nhà tôi có {near}.', '집 근처에는 {near}[이/가] 있습니다.'),
   ('Tôi thích nơi này vì khu này rất {good}.', '저는 이곳이 {good:해서} 좋습니다.')],
  [('Hiện nay tôi đang sống ở một {type} tại {city}.', '지금 저는 {city}에 있는 {type}에서 살고 있습니다.'),
   ('Nhà tôi không rộng lắm nhưng có {rooms} phòng ngủ, một phòng khách và một cái bếp nhỏ.', '집이 아주 넓지는 않지만 침실 {rooms}와 거실 하나, 작은 부엌이 있습니다.'),
   ('Điều tôi thích nhất là khu này rất {good}.', '가장 마음에 드는 점은 이 동네가 아주 {good:다}는 것입니다.'),
   ('Ngoài ra, gần nhà tôi còn có {near}, nên sinh hoạt rất tiện.', '게다가 집 근처에 {near}[이/가] 있어서 생활하기가 아주 편합니다.'),
   ('Tôi đã sống ở đây khá lâu và chưa muốn chuyển đi nơi khác.', '저는 여기서 꽤 오래 살았고, 아직은 다른 곳으로 이사하고 싶지 않습니다.')])

FEEL = [('바쁘지만 재미있음', 'bận nhưng thú vị', {'다': '바쁘지만 재미있습니다', '해서': '바쁘지만 재미있어서'}), ('힘들지만 보람 있음', 'vất vả nhưng có ý nghĩa', {'다': '힘들지만 보람이 있습니다', '해서': '힘들지만 보람이 있어서'}),
        ('안정적임', 'ổn định', {'다': '안정적입니다', '해서': '안정적이어서'})]
PLAN = [('베트남 지사 근무', 'làm việc ở chi nhánh Việt Nam', {'고': '베트남 지사에서 일하고', '수': '베트남 지사에서 일할 수'}), ('승진', 'được thăng chức', {'고': '승진하고', '수': '승진할 수'}),
        ('내 사업 시작', 'mở công ty riêng', {'고': '제 회사를 차리고', '수': '제 회사를 차릴 수'}), ('새 분야 공부', 'học thêm một lĩnh vực mới', {'고': '새로운 분야를 더 배우고', '수': '새로운 분야를 더 배울 수'})]
topic('work', '나와 주변', '회사·업무', 'Anh/chị hãy nói về công việc của mình.', '하시는 일에 대해 말해 주세요.',
  [('co', '어떤 곳에서 일하나요?', O(('무역 회사', 'một công ty thương mại'), ('IT 회사', 'một công ty công nghệ thông tin'), ('제조 회사', 'một công ty sản xuất'), ('은행', 'một ngân hàng'), ('학교', 'một trường học'), ('병원', 'một bệnh viện'))),
   ('dept', '어떤 일을 맡고 있나요?', O(('영업', 'kinh doanh'), ('마케팅', 'marketing'), ('인사', 'nhân sự'), ('회계', 'kế toán'), ('개발', 'phát triển phần mềm'), ('고객 상담', 'chăm sóc khách hàng'))),
   ('years', '일한 지 얼마나 됐나요?', O(('1년', 'một năm'), ('3년', 'ba năm'), ('5년', 'năm năm'), ('10년', 'mười năm'))), ('feel', '일이 어떤가요?', FEEL), ('plan', '앞으로 무엇을 하고 싶은가요?', PLAN)],
  [('Tôi làm việc ở {co}.', '저는 {co}에서 일합니다.'),
   ('Tôi làm ở bộ phận {dept}.', '저는 {dept} 부서에서 일합니다.'),
   ('Tôi đã làm ở đây {years} rồi.', '여기서 일한 지 {years}[이/가] 됐습니다.'),
   ('Công việc của tôi {feel}.', '제 일은 {feel:다}.'),
   ('Sau này tôi muốn {plan}.', '저는 나중에 {plan:고} 싶습니다.')],
  [('Hiện nay tôi đang làm việc cho {co} ở Hàn Quốc.', '지금 저는 한국에 있는 {co}에서 일하고 있습니다.'),
   ('Tôi phụ trách mảng {dept} và đã làm công việc này được {years}.', '저는 {dept} 업무를 맡고 있고, 이 일을 한 지 {years}[이/가] 됐습니다.'),
   ('Mỗi ngày tôi thường họp với đồng nghiệp, viết báo cáo và trao đổi với khách hàng.', '저는 매일 동료들과 회의를 하고, 보고서를 쓰고, 고객과 이야기를 나눕니다.'),
   ('Nói thật là công việc của tôi {feel}, nên tôi khá hài lòng.', '솔직히 제 일은 {feel:해서} 꽤 만족하고 있습니다.'),
   ('Trong tương lai, tôi hy vọng có thể {plan}.', '앞으로는 {plan:수} 있으면 좋겠습니다.'),
   ('Đó cũng là một trong những lý do tôi học tiếng Việt.', '그것이 제가 베트남어를 배우는 이유 가운데 하나이기도 합니다.')])

WHY = [('일 때문에', 'vì công việc', {'해서': '일 때문에', '이유': '일 때문'}), ('베트남 여행을 가려고', 'để đi du lịch Việt Nam', {'해서': '베트남으로 여행을 가려고', '이유': '베트남으로 여행을 가기 위해서'}),
       ('베트남 친구가 있어서', 'vì tôi có bạn người Việt', {'해서': '베트남 친구가 있어서', '이유': '베트남 친구가 있기 때문'}), ('베트남 문화가 좋아서', 'vì tôi thích văn hóa Việt Nam', {'해서': '베트남 문화를 좋아해서', '이유': '베트남 문화를 좋아하기 때문'})]
HOW = O(('휴대폰 앱으로', 'bằng ứng dụng trên điện thoại'), ('어학원에서', 'ở trung tâm ngoại ngữ'), ('유튜브로', 'qua YouTube'), ('베트남 친구와 이야기하면서', 'bằng cách nói chuyện với bạn người Việt'))
topic('study_vi', '나와 주변', '베트남어 공부', 'Tại sao anh/chị học tiếng Việt?', '왜 베트남어를 배우세요?',
  [('why', '왜 배우나요?', WHY), ('long', '배운 지 얼마나 됐나요?', O(('3개월', 'ba tháng'), ('6개월', 'sáu tháng'), ('1년', 'một năm'), ('2년', 'hai năm'))), ('how', '어떻게 공부하나요?', HOW),
   ('hard', '무엇이 가장 어려운가요?', O(('성조', 'thanh điệu'), ('발음', 'phát âm'), ('듣기', 'kỹ năng nghe'), ('어휘', 'từ vựng'))), ('freq', '얼마나 자주 공부하나요?', FREQ)],
  [('Tôi học tiếng Việt {why}.', '저는 {why:해서} 베트남어를 배웁니다.'),
   ('Tôi đã học được {long} rồi.', '배운 지 {long}[이/가] 됐습니다.'),
   ('Tôi học {how}.', '저는 {how} 공부합니다.'),
   ('Đối với tôi, {hard} là khó nhất.', '저에게는 {hard}[이/가] 가장 어렵습니다.'),
   ('Nhưng tiếng Việt rất thú vị.', '하지만 베트남어는 아주 재미있습니다.')],
  [('Tôi bắt đầu học tiếng Việt cách đây {long}, chủ yếu là {why}.', '저는 {long} 전에 베트남어를 배우기 시작했는데, 가장 큰 이유는 {why:이유}입니다.'),
   ('Tôi thường học {how}, và cố gắng học {freq}.', '보통 {how} 공부하고, {freq} 공부하려고 노력합니다.'),
   ('Lúc đầu tôi thấy {hard} khó nhất.', '처음에는 {hard}[이/가] 가장 어려웠습니다.'),
   ('Nhưng càng học, tôi càng thấy tiếng Việt thú vị.', '하지만 배우면 배울수록 베트남어가 더 재미있습니다.'),
   ('Mục tiêu của tôi là có thể nói chuyện tự nhiên với người Việt mà không cần phiên dịch.', '제 목표는 통역 없이도 베트남 사람들과 자연스럽게 이야기하는 것입니다.')])

MWHY = [('스트레스 해소', 'giúp tôi giảm căng thẳng', {'다': '스트레스가 풀립니다', '이유': '스트레스가 풀리기 때문'}), ('많이 웃게 됨', 'làm tôi cười nhiều', {'다': '많이 웃게 됩니다', '이유': '많이 웃게 되기 때문'}),
        ('새로운 것을 알게 됨', 'cho tôi biết thêm nhiều điều mới', {'다': '새로운 것을 많이 알게 됩니다', '이유': '새로운 것을 많이 알게 되기 때문'})]
topic('movie', '여가·취미', '영화·TV', 'Anh/chị thường xem phim gì? Hãy nói về việc xem phim của anh/chị.', '주로 어떤 영화를 보세요? 영화 보는 것에 대해 말해 주세요.',
  [('genre', '어떤 영화를 좋아하나요?', O(('코미디 영화', 'phim hài'), ('액션 영화', 'phim hành động'), ('로맨스 영화', 'phim tình cảm'), ('공포 영화', 'phim kinh dị'), ('다큐멘터리', 'phim tài liệu'))),
   ('where', '주로 어디에서 보나요?', O(('영화관에서', 'ở rạp chiếu phim'), ('집에서', 'ở nhà'), ('휴대폰으로', 'trên điện thoại'))), ('who', '누구와 보나요?', WHO), ('freq', '얼마나 자주 보나요?', FREQ), ('why', '영화를 보면 무엇이 좋은가요?', MWHY)],
  [('Tôi thích xem {genre}.', '저는 {genre}[을/를] 좋아합니다.'),
   ('Tôi thường xem phim {where}.', '저는 보통 {where} 영화를 봅니다.'),
   ('Tôi xem phim {who}.', '영화는 {who} 봅니다.'),
   ('Tôi xem phim {freq}.', '저는 {freq} 영화를 봅니다.'),
   ('Xem phim {why}.', '영화를 보면 {why:다}.')],
  [('Trong các loại phim, tôi thích {genre} nhất.', '여러 영화 가운데 저는 {genre}[을/를] 가장 좋아합니다.'),
   ('Tôi thường xem phim {where} {freq}.', '저는 보통 {where} {freq} 영화를 봅니다.'),
   ('Tôi hay xem {who}, xem xong tôi thường tìm đọc thêm về bộ phim đó.', '영화는 {who} 자주 보는데, 보고 나서는 그 영화에 대한 글을 더 찾아 읽곤 합니다.'),
   ('Lý do tôi thích xem phim là vì nó {why}.', '제가 영화 보는 것을 좋아하는 이유는 {why:이유}입니다.'),
   ('Gần đây tôi cũng xem phim Việt Nam để luyện nghe tiếng Việt.', '요즘은 베트남어 듣기를 연습하려고 베트남 영화도 봅니다.')])

SPORT = [('걷기', 'đi bộ', {'을': '걷기를', '려고': '걸으려고'}), ('달리기', 'chạy bộ', {'을': '달리기를', '려고': '달리려고'}), ('헬스', 'tập gym', {'을': '헬스를', '려고': '헬스를 하려고'}), ('수영', 'đi bơi', {'을': '수영을', '려고': '수영을 하려고'}),
         ('요가', 'tập yoga', {'을': '요가를', '려고': '요가를 하려고'}), ('축구', 'đá bóng', {'을': '축구를', '려고': '축구를 하려고'}), ('등산', 'leo núi', {'을': '등산을', '려고': '등산을 하려고'})]
SGOOD = [('건강해짐', 'khỏe hơn', {'다': '더 건강해집니다', '것': '더 건강해진'}), ('스트레스가 줄어듦', 'bớt căng thẳng', {'다': '스트레스가 줄어듭니다', '것': '스트레스가 줄어든'}),
         ('잠을 잘 자게 됨', 'ngủ ngon hơn', {'다': '잠을 더 잘 자게 됩니다', '것': '잠을 더 잘 자게 된'}), ('살이 빠짐', 'giảm cân', {'다': '살이 빠집니다', '것': '살이 빠진'})]
topic('exercise', '여가·취미', '운동', 'Anh/chị có hay tập thể dục không? Hãy nói về việc đó.', '운동을 자주 하세요? 운동에 대해 말해 주세요.',
  [('sport', '어떤 운동을 하나요?', SPORT), ('where', '어디에서 하나요?', O(('집 근처 공원에서', 'ở công viên gần nhà'), ('헬스장에서', 'ở phòng tập'), ('집에서', 'ở nhà'), ('회사 근처에서', 'ở gần công ty'))),
   ('freq', '얼마나 자주 하나요?', FREQ), ('who', '누구와 하나요?', WHO), ('good', '운동을 하면 무엇이 좋은가요?', SGOOD)],
  [('Tôi thích {sport}.', '저는 {sport:을} 좋아합니다.'),
   ('Tôi thường {sport} {where}.', '저는 보통 {where} {sport:을} 합니다.'),
   ('Tôi tập {freq}.', '저는 {freq} 운동합니다.'),
   ('Tôi thường tập {who}.', '운동은 보통 {who} 합니다.'),
   ('Tập thể dục giúp tôi {good}.', '운동을 하면 {good:다}.')],
  [('Vì công việc phải ngồi nhiều, tôi cố gắng {sport} {freq}.', '일할 때 오래 앉아 있어야 해서, 저는 {freq} {sport:려고} 노력합니다.'),
   ('Tôi thường tập {where} sau khi tan làm.', '저는 보통 퇴근한 뒤에 {where} 운동합니다.'),
   ('Tôi hay tập {who}, vì như vậy tôi không thấy chán.', '운동은 {who} 자주 하는데, 그렇게 하면 지루하지 않기 때문입니다.'),
   ('Từ khi bắt đầu tập, tôi thấy mình {good} rõ rệt.', '운동을 시작한 뒤로 제가 확실히 {good:것} 것을 느낍니다.'),
   ('Tôi nghĩ tập thể dục đều đặn là thói quen tốt nhất của tôi.', '저는 꾸준히 운동하는 것이 저의 가장 좋은 습관이라고 생각합니다.')])

DID = [('바다 수영', 'tắm biển', {'다': '바다에서 수영을 했습니다', '고': '바다에서 수영을 했고'}), ('맛있는 음식 먹기', 'ăn nhiều món ngon', {'다': '맛있는 음식을 많이 먹었습니다', '고': '맛있는 음식을 많이 먹었고'}),
       ('유명한 곳 구경', 'tham quan những nơi nổi tiếng', {'다': '유명한 곳들을 구경했습니다', '고': '유명한 곳들을 구경했고'}), ('사진 많이 찍기', 'chụp rất nhiều ảnh', {'다': '사진을 아주 많이 찍었습니다', '고': '사진을 아주 많이 찍었고'})]
TFEEL = [('아주 즐거웠음', 'rất vui', {'다': '아주 즐거웠습니다'}), ('잊을 수 없음', 'không thể nào quên', {'다': '절대 잊을 수 없습니다'}), ('피곤했지만 보람 있었음', 'mệt nhưng rất đáng', {'다': '피곤했지만 그만한 보람이 있었습니다'})]
topic('trip', '여행·출장', '여행', 'Anh/chị hãy kể về một chuyến du lịch đáng nhớ.', '기억에 남는 여행을 이야기해 주세요.',
  [('place', '어디로 갔나요?', O(('제주도', 'đảo Jeju'), ('부산', 'Busan'), ('다낭', 'Đà Nẵng'), ('하노이', 'Hà Nội'), ('호찌민시', 'Thành phố Hồ Chí Minh'), ('일본', 'Nhật Bản'))),
   ('when', '언제 갔나요?', O(('작년에', 'năm ngoái'), ('지난여름에', 'mùa hè vừa rồi'), ('몇 달 전에', 'cách đây mấy tháng'), ('2년 전에', 'cách đây hai năm'))), ('who', '누구와 갔나요?', WHO), ('did', '거기에서 무엇을 했나요?', DID), ('feel', '여행이 어땠나요?', TFEEL)],
  [('{when} tôi đã đi {place}.', '저는 {when} {place}에 다녀왔습니다.'),
   ('Tôi đi {who}.', '{who} 갔습니다.'),
   ('Ở đó, tôi đã {did}.', '거기에서 {did:다}.'),
   ('Chuyến đi đó {feel}.', '그 여행은 {feel:다}.'),
   ('Tôi muốn đi lại một lần nữa.', '저는 그곳에 한 번 더 가고 싶습니다.')],
  [('Chuyến đi tôi nhớ nhất là chuyến đi {place} {when}.', '제가 가장 기억에 남는 여행은 {when} 다녀온 {place} 여행입니다.'),
   ('Lúc đó tôi đi {who} trong khoảng bốn ngày.', '그때 저는 {who} 나흘쯤 다녀왔습니다.'),
   ('Ở đó tôi đã {did}, và thời tiết cũng rất đẹp.', '거기에서 저는 {did:고}, 날씨도 아주 좋았습니다.'),
   ('Điều làm tôi ấn tượng nhất là người dân ở đó rất thân thiện.', '가장 인상 깊었던 것은 그곳 사람들이 아주 친절했다는 점입니다.'),
   ('Nhìn chung, chuyến đi đó {feel}.', '전체적으로 그 여행은 {feel:다}.'),
   ('Nếu có cơ hội, tôi nhất định sẽ quay lại.', '기회가 있으면 저는 꼭 다시 갈 것입니다.')])

# ── 2026-12-03 주제 넷 더: 고향 · 음악 · 쇼핑 · 요리 ──
KIND = O(('큰 도시', 'một thành phố lớn'), ('작은 도시', 'một thành phố nhỏ'), ('바닷가 도시', 'một thành phố ven biển'), ('시골 마을', 'một vùng quê yên bình'))
FAMOUS = O(('맛있는 음식', 'đồ ăn ngon'), ('아름다운 바다', 'biển đẹp'), ('오래된 절', 'những ngôi chùa cổ'), ('아름다운 산', 'núi đẹp'))
WEATHER = [('사계절이 뚜렷함', 'có bốn mùa rõ rệt', {'다': '사계절이 뚜렷합니다'}), ('여름에 덥고 겨울에 추움', 'mùa hè nóng, mùa đông lạnh', {'다': '여름에는 덥고 겨울에는 춥습니다'}),
           ('일 년 내내 따뜻한 편', 'khá ấm áp quanh năm', {'다': '일 년 내내 따뜻한 편입니다'})]
VISIT = O(('명절마다', 'vào mỗi dịp lễ Tết'), ('한 달에 한 번', 'mỗi tháng một lần'), ('일 년에 한두 번', 'một hai lần một năm'))
topic('hometown', '나와 주변', '고향', 'Anh/chị hãy giới thiệu về quê hương của mình.', '고향을 소개해 주세요.',
  [('town', '고향이 어디인가요?', CITY), ('kind', '어떤 곳인가요?', KIND), ('famous', '무엇으로 유명한가요?', FAMOUS), ('weather', '날씨는 어떤가요?', WEATHER), ('visit', '얼마나 자주 가나요?', VISIT)],
  [('Quê tôi ở {town}.', '제 고향은 {town}입니다.'),
   ('Quê tôi là {kind}.', '제 고향은 {kind}입니다.'),
   ('Quê tôi nổi tiếng về {famous}.', '제 고향은 {famous}[으로/로] 유명합니다.'),
   ('Thời tiết ở quê tôi {weather}.', '고향의 날씨는 {weather:다}.'),
   ('Tôi về quê {visit}.', '저는 {visit} 고향에 갑니다.')],
  [('Tôi sinh ra và lớn lên ở {town}, {kind} của Hàn Quốc.', '저는 한국의 {kind}인 {town}에서 태어나고 자랐습니다.'),
   ('Nói đến quê tôi, người ta thường nghĩ ngay đến {famous}.', '제 고향이라고 하면 사람들은 보통 {famous}[을/를] 먼저 떠올립니다.'),
   ('Về thời tiết, quê tôi {weather}.', '날씨를 말하자면, 제 고향은 {weather:다}.'),
   ('Bây giờ tôi sống xa quê, nhưng tôi vẫn về thăm {visit}.', '지금은 고향을 떠나 살지만, {visit} 찾아갑니다.'),
   ('Mỗi lần về quê, tôi cảm thấy rất thoải mái và bình yên.', '고향에 갈 때마다 마음이 아주 편안해집니다.'),
   ('Nếu có dịp, tôi muốn giới thiệu quê tôi với các bạn Việt Nam.', '기회가 되면 베트남 친구들에게 제 고향을 소개하고 싶습니다.')])

GENRE = O(('발라드', 'nhạc ballad'), ('케이팝', 'nhạc K-pop'), ('클래식', 'nhạc cổ điển'), ('재즈', 'nhạc jazz'), ('힙합', 'nhạc hip-hop'))
MWHEN = O(('출퇴근할 때', 'khi đi làm và về nhà'), ('운동할 때', 'khi tập thể dục'), ('자기 전에', 'trước khi đi ngủ'), ('일하거나 공부할 때', 'khi làm việc hoặc học bài'))
MHOW = O(('휴대폰으로', 'bằng điện thoại'), ('이어폰으로', 'bằng tai nghe'), ('스피커로', 'bằng loa'))
MFEEL = [('마음이 편안해짐', 'thấy thoải mái', {'다': '마음이 편안해집니다', '해서': '마음이 편안해져서'}), ('기운이 남', 'thấy có thêm năng lượng', {'다': '기운이 납니다', '해서': '기운이 나서'}),
         ('스트레스가 풀림', 'thấy hết căng thẳng', {'다': '스트레스가 풀립니다', '해서': '스트레스가 풀려서'})]
topic('music', '여가·취미', '음악', 'Anh/chị thích nghe nhạc gì? Hãy nói về sở thích âm nhạc của mình.', '어떤 음악을 좋아하나요? 음악 취향을 말해 주세요.',
  [('genre', '어떤 음악을 주로 듣나요?', GENRE), ('when', '언제 듣나요?', MWHEN), ('how', '무엇으로 듣나요?', MHOW), ('feel', '음악을 들으면 어떤가요?', MFEEL)],
  [('Tôi rất thích nghe nhạc.', '저는 음악 듣는 것을 아주 좋아합니다.'),
   ('Tôi thường nghe {genre}.', '주로 듣는 음악은 {genre}입니다.'),
   ('Tôi nghe nhạc {when}.', '저는 {when} 음악을 듣습니다.'),
   ('Tôi thường nghe {how}.', '보통 {how} 듣습니다.'),
   ('Khi nghe nhạc, tôi {feel}.', '음악을 들으면 {feel:다}.')],
  [('Âm nhạc là một phần không thể thiếu trong cuộc sống của tôi.', '음악은 제 삶에서 빼놓을 수 없는 부분입니다.'),
   ('Trong các thể loại, tôi thích {genre} nhất.', '여러 장르 가운데 제가 가장 좋아하는 것은 {genre}입니다.'),
   ('Tôi thường nghe nhạc {how}, nhất là {when}.', '저는 보통 {how} 음악을 듣는데, 특히 {when} 많이 듣습니다.'),
   ('Mỗi khi nghe nhạc, tôi {feel}, nên làm việc cũng hiệu quả hơn.', '음악을 들을 때마다 {feel:해서} 일도 더 잘됩니다.'),
   ('Gần đây tôi cũng bắt đầu nghe nhạc Việt để luyện nghe tiếng Việt.', '요즘은 베트남어 듣기를 연습하려고 베트남 노래도 듣기 시작했습니다.'),
   ('Tôi mong một ngày nào đó có thể hát được một bài hát tiếng Việt.', '언젠가 베트남어 노래를 한 곡 부를 수 있으면 좋겠습니다.')])

SPLACE = [('온라인 쇼핑몰', 'trên mạng', {'에서': '온라인으로'}), ('백화점', 'ở trung tâm thương mại', {'에서': '백화점에서'}), ('대형 마트', 'ở siêu thị lớn', {'에서': '대형 마트에서'}), ('전통 시장', 'ở chợ truyền thống', {'에서': '전통 시장에서'})]
SITEM = O(('옷', 'quần áo'), ('신발', 'giày dép'), ('화장품', 'mỹ phẩm'), ('전자 제품', 'đồ điện tử'), ('식료품', 'thực phẩm'))
SWHY = [('값이 쌈', 'giá rẻ', {'해서': '값이 싸서'}), ('종류가 많음', 'có nhiều loại', {'해서': '종류가 많아서'}), ('시간이 절약됨', 'tiết kiệm thời gian', {'해서': '시간이 절약되어서'}),
        ('직접 보고 살 수 있음', 'có thể xem tận mắt trước khi mua', {'해서': '직접 보고 살 수 있어서'})]
topic('shopping', '여가·취미', '쇼핑', 'Anh/chị thường mua sắm ở đâu? Hãy nói về thói quen mua sắm của mình.', '주로 어디에서 쇼핑하나요? 쇼핑 습관을 말해 주세요.',
  [('place', '주로 어디에서 사나요?', SPLACE), ('item', '무엇을 자주 사나요?', SITEM), ('freq', '얼마나 자주 쇼핑하나요?', FREQ), ('who', '누구와 쇼핑하나요?', WHO), ('why', '거기서 사는 이유는 무엇인가요?', SWHY)],
  [('Tôi thường mua sắm {place}.', '저는 주로 {place:에서} 쇼핑합니다.'),
   ('Tôi hay mua {item}.', '{item}[을/를] 자주 삽니다.'),
   ('Tôi mua sắm {freq}.', '쇼핑은 {freq} 합니다.'),
   ('Tôi thường mua sắm {who}.', '보통 {who} 쇼핑합니다.'),
   ('Tôi thích mua {place} vì {why}.', '{place:에서} 사는 것을 좋아하는데, {why:해서} 그렇습니다.')],
  [('Tôi không phải là người nghiện mua sắm, nhưng tôi vẫn mua sắm {freq}.', '저는 쇼핑에 빠진 사람은 아니지만, 그래도 {freq} 쇼핑을 합니다.'),
   ('Tôi chủ yếu mua sắm {place} vì {why}.', '주로 {place:에서} 쇼핑하는데, {why:해서} 그렇습니다.'),
   ('Thứ tôi mua nhiều nhất là {item}.', '제가 가장 많이 사는 것은 {item}입니다.'),
   ('Trước khi mua, tôi thường so sánh giá và đọc đánh giá của những người đã mua.', '사기 전에는 보통 값을 비교하고 먼저 산 사람들의 후기를 읽습니다.'),
   ('Tôi thường mua sắm {who}, vì như vậy tôi thấy thoải mái hơn.', '보통 {who} 쇼핑하는데, 그렇게 하는 편이 더 편합니다.'),
   ('Khi sang Việt Nam, tôi muốn thử trả giá ở chợ bằng tiếng Việt.', '베트남에 가면 시장에서 베트남어로 값을 깎아 보고 싶습니다.')])

CCAN = [('잘하는 편', 'nấu ăn khá giỏi', {'다': '꽤 잘하는 편입니다'}), ('조금 할 줄 앎', 'biết nấu ăn một chút', {'다': '조금 할 줄 압니다'}), ('잘 못함', 'nấu ăn không giỏi lắm', {'다': '잘하지는 못합니다'})]
CDISH = O(('김치찌개', 'canh kim chi'), ('된장찌개', 'canh tương đậu'), ('불고기', 'món bulgogi'), ('볶음밥', 'cơm chiên'), ('라면', 'mì gói'), ('파스타', 'mì Ý'))
CWHOM = [('나 자신', 'cho bản thân', {'을': '저 자신을'}), ('가족', 'cho gia đình', {'을': '가족을'}), ('친구들', 'cho bạn bè', {'을': '친구들을'})]
VDISH = O(('쌀국수', 'phở'), ('반미', 'bánh mì'), ('분짜', 'bún chả'), ('월남쌈', 'gỏi cuốn'))
topic('cooking', '여가·취미', '요리', 'Anh/chị có hay nấu ăn không? Hãy nói về việc nấu ăn của mình.', '요리를 자주 하나요? 요리에 대해 말해 주세요.',
  [('can', '요리를 얼마나 하나요?', CCAN), ('freq', '얼마나 자주 하나요?', FREQ), ('dish', '가장 잘 만드는 음식은 무엇인가요?', CDISH), ('whom', '주로 누구를 위해 요리하나요?', CWHOM), ('vdish', '배워 보고 싶은 베트남 음식은 무엇인가요?', VDISH)],
  [('Tôi {can}.', '저는 요리를 {can:다}.'),
   ('Tôi nấu ăn {freq}.', '요리는 {freq} 합니다.'),
   ('Món tôi nấu ngon nhất là {dish}.', '제가 가장 잘 만드는 음식은 {dish}입니다.'),
   ('Tôi thường nấu {whom}.', '보통 {whom:을} 위해 요리합니다.'),
   ('Tôi muốn học nấu {vdish}.', '{vdish} 만드는 법을 배우고 싶습니다.')],
  [('Tôi {can}, và tôi rất thích vào bếp.', '저는 요리를 {can:다}. 그리고 부엌에 들어가는 것을 아주 좋아합니다.'),
   ('Tôi thường nấu ăn {freq}.', '저는 보통 {freq} 요리합니다.'),
   ('Món tủ của tôi là {dish}, ai ăn cũng khen ngon.', '제가 가장 자신 있는 음식은 {dish}인데, 먹어 본 사람마다 맛있다고 합니다.'),
   ('Tôi thấy vui nhất khi nấu {whom}.', '{whom:을} 위해 요리할 때가 가장 즐겁습니다.'),
   ('Nấu ăn ở nhà vừa tiết kiệm vừa tốt cho sức khỏe.', '집에서 요리하면 돈도 아끼고 건강에도 좋습니다.'),
   ('Lần tới, tôi muốn thử nấu {vdish} theo công thức của người Việt.', '다음에는 베트남 사람들의 조리법대로 {vdish}[을/를] 만들어 보고 싶습니다.')])

# ── 2026-12-03 주제 다섯 더: 학교·전공 · 독서 · 출장 · 집에서 보내는 휴가 · 한국 소개 ──
MAJOR = O(('경영학', 'quản trị kinh doanh'), ('컴퓨터공학', 'công nghệ thông tin'), ('영어영문학', 'ngôn ngữ Anh'), ('경제학', 'kinh tế'), ('디자인', 'thiết kế'), ('공학', 'kỹ thuật'))
SWHEN = [('지금 다니고 있음', 'đang học đại học', {'다': '지금 다니고 있습니다'}), ('몇 년 전에 졸업함', 'đã tốt nghiệp cách đây mấy năm', {'다': '몇 년 전에 졸업했습니다'}), ('오래전에 졸업함', 'đã tốt nghiệp từ lâu', {'다': '오래전에 졸업했습니다'})]
MWHY = [('재미있어서', 'vì tôi thấy ngành này thú vị', {'해서': '이 전공이 재미있어서'}), ('취업이 잘돼서', 'vì ngành này dễ xin việc', {'해서': '취업이 잘되는 전공이라서'}), ('부모님이 권해서', 'vì bố mẹ tôi khuyên', {'해서': '부모님이 권하셔서'})]
SMEM = [('친구들과 여행 간 일', 'đi du lịch với bạn bè', {'것': '친구들과 여행을 간 것'}), ('동아리 활동', 'tham gia câu lạc bộ', {'것': '동아리 활동을 한 것'}), ('밤새워 시험공부한 일', 'thức trắng đêm ôn thi', {'것': '밤을 새워 시험공부를 한 것'})]
topic('school', '나와 주변', '학교·전공', 'Anh/chị hãy nói về trường học và chuyên ngành của mình.', '학교와 전공에 대해 말해 주세요.',
  [('major', '전공이 무엇인가요?', MAJOR), ('when', '지금 다니나요, 졸업했나요?', SWHEN), ('why', '왜 그 전공을 골랐나요?', MWHY), ('memory', '가장 기억에 남는 일은 무엇인가요?', SMEM)],
  [('Chuyên ngành của tôi là {major}.', '제 전공은 {major}입니다.'),
   ('Tôi {when}.', '대학교는 {when:다}.'),
   ('Tôi chọn ngành này {why}.', '{why:해서} 이 전공을 골랐습니다.'),
   ('Kỷ niệm tôi nhớ nhất là {memory}.', '가장 기억에 남는 일은 {memory:것}입니다.'),
   ('Cuộc sống sinh viên rất vui.', '대학 생활은 아주 즐겁습니다.')],
  [('Chuyên ngành của tôi ở đại học là {major}.', '대학교에서 제 전공은 {major}입니다.'),
   ('Về việc học, tôi {when}.', '학교는 {when:다}.'),
   ('Tôi chọn ngành này {why}, và đến bây giờ tôi vẫn không hối hận.', '{why:해서} 이 전공을 골랐고, 지금도 후회하지 않습니다.'),
   ('Ngoài giờ học, tôi còn có nhiều kỷ niệm đẹp với bạn bè.', '수업 말고도 친구들과 좋은 추억이 많습니다.'),
   ('Trong đó, kỷ niệm tôi nhớ nhất là {memory}.', '그중에서 가장 기억에 남는 일은 {memory:것}입니다.'),
   ('Tôi nghĩ thời sinh viên là khoảng thời gian đẹp nhất của đời người.', '대학 시절은 인생에서 가장 아름다운 때라고 생각합니다.')])

BKIND = O(('소설', 'tiểu thuyết'), ('자기 계발서', 'sách phát triển bản thân'), ('역사책', 'sách lịch sử'), ('수필', 'tản văn'), ('만화', 'truyện tranh'))
BWHEN = O(('자기 전에', 'trước khi đi ngủ'), ('출퇴근길에', 'trên đường đi làm'), ('주말에', 'vào cuối tuần'))
BAMT = O(('한 달에 한 권', 'mỗi tháng một cuốn'), ('한 달에 두세 권', 'mỗi tháng hai ba cuốn'), ('일 년에 서너 권', 'mỗi năm ba bốn cuốn'))
BFORM = O(('종이책', 'sách giấy'), ('전자책', 'sách điện tử'))
BGOOD = [('생각이 넓어짐', 'mở rộng suy nghĩ', {'다': '생각이 넓어집니다', '해서': '생각이 넓어져서'}), ('마음이 차분해짐', 'thấy bình tĩnh hơn', {'다': '마음이 차분해집니다', '해서': '마음이 차분해져서'}),
         ('새로운 것을 배움', 'học được nhiều điều mới', {'다': '새로운 것을 많이 배웁니다', '해서': '새로운 것을 많이 배워서'})]
topic('reading', '여가·취미', '독서', 'Anh/chị có thích đọc sách không? Hãy nói về thói quen đọc sách của mình.', '책 읽기를 좋아하나요? 독서 습관을 말해 주세요.',
  [('kind', '어떤 책을 주로 읽나요?', BKIND), ('when', '언제 읽나요?', BWHEN), ('amount', '얼마나 읽나요?', BAMT), ('form', '종이책과 전자책 중 어느 쪽인가요?', BFORM), ('good', '책을 읽으면 무엇이 좋은가요?', BGOOD)],
  [('Tôi thích đọc sách.', '저는 책 읽는 것을 좋아합니다.'),
   ('Tôi thường đọc {kind}.', '주로 {kind}[을/를] 읽습니다.'),
   ('Tôi đọc sách {when}.', '책은 {when} 읽습니다.'),
   ('Tôi đọc khoảng {amount}.', '{amount}쯤 읽습니다.'),
   ('Đọc sách giúp tôi {good}.', '책을 읽으면 {good:다}.')],
  [('Đọc sách là thói quen tôi giữ từ nhỏ.', '책 읽기는 제가 어릴 때부터 지켜 온 습관입니다.'),
   ('Trong các loại sách, tôi thích {kind} nhất.', '여러 가지 책 가운데 {kind}[을/를] 가장 좋아합니다.'),
   ('Dù bận, tôi vẫn cố gắng đọc khoảng {amount}, thường là {when}.', '바빠도 {amount}쯤은 읽으려고 하고, 주로 {when} 읽습니다.'),
   ('Tôi thích đọc {form} hơn.', '저는 {form}[으로/로] 읽는 편을 더 좋아합니다.'),
   ('Tôi nghĩ đọc sách giúp tôi {good}.', '책을 읽으면 {good:해서} 좋다고 생각합니다.'),
   ('Sau này tôi muốn đọc thử một cuốn sách bằng tiếng Việt.', '나중에는 베트남어로 된 책도 한 권 읽어 보고 싶습니다.')])

TPLACE = O(('베트남', 'Việt Nam'), ('일본', 'Nhật Bản'), ('미국', 'Mỹ'), ('중국', 'Trung Quốc'), ('부산', 'Busan'), ('제주도', 'đảo Jeju'))
TFREQ = O(('한 달에 한 번', 'mỗi tháng một lần'), ('일 년에 두세 번', 'mỗi năm hai ba lần'), ('가끔', 'thỉnh thoảng'))
TPURP = [('거래처 회의', 'họp với đối tác', {'려고': '거래처와 회의를 하려고', '것': '거래처와 회의를 하는 것'}), ('공장 방문', 'thăm nhà máy', {'려고': '공장을 방문하려고', '것': '공장을 방문하는 것'}),
         ('전시회 참가', 'tham gia triển lãm', {'려고': '전시회에 참가하려고', '것': '전시회에 참가하는 것'}), ('교육 받기', 'tham gia khóa đào tạo', {'려고': '교육을 받으려고', '것': '교육을 받는 것'})]
TDAYS = O(('이틀', 'hai ngày'), ('사흘', 'ba ngày'), ('일주일', 'một tuần'))
TFEEL = [('힘들지만 보람 있음', 'mệt nhưng có ý nghĩa', {'다': '힘들지만 보람이 있었습니다'}), ('새로운 경험이 됨', 'là một trải nghiệm mới', {'다': '새로운 경험이 되었습니다'}), ('많이 배움', 'giúp tôi học được nhiều điều', {'다': '많은 것을 배우게 해 주었습니다'})]
topic('biztrip', '여행·출장', '출장', 'Anh/chị có hay đi công tác không? Hãy kể về một chuyến công tác.', '출장을 자주 가나요? 출장 간 이야기를 해 주세요.',
  [('freq', '얼마나 자주 가나요?', TFREQ), ('place', '최근에 어디로 갔나요?', TPLACE), ('purpose', '무엇을 하러 갔나요?', TPURP), ('days', '며칠 있었나요?', TDAYS), ('feel', '그 출장은 어땠나요?', TFEEL)],
  [('Tôi đi công tác {freq}.', '저는 {freq} 출장을 갑니다.'),
   ('Gần đây tôi đã đi công tác ở {place}.', '최근에는 {place}[으로/로] 출장을 다녀왔습니다.'),
   ('Tôi đi để {purpose}.', '{purpose:려고} 갔습니다.'),
   ('Tôi ở đó {days}.', '거기에 {days} 있었습니다.'),
   ('Chuyến công tác đó {feel}.', '그 출장은 {feel:다}.')],
  [('Vì công việc, tôi phải đi công tác {freq}.', '일 때문에 저는 {freq} 출장을 가야 합니다.'),
   ('Chuyến công tác gần đây nhất của tôi là ở {place}, kéo dài {days}.', '가장 최근에는 {place}에서 {days} 동안 출장 일정을 보냈습니다.'),
   ('Mục đích chính của chuyến đi là {purpose}.', '출장의 주된 목적은 {purpose:것}이었습니다.'),
   ('Lịch làm việc khá dày nên tôi không có nhiều thời gian tham quan.', '일정이 꽤 빡빡해서 구경할 시간은 많지 않았습니다.'),
   ('Tuy vậy, chuyến công tác đó {feel}.', '그래도 그 출장은 {feel:다}.'),
   ('Lần sau, tôi muốn sắp xếp thêm một ngày để đi dạo quanh thành phố.', '다음에는 하루를 더 내서 도시를 둘러보고 싶습니다.')])

HACT = [('밀린 잠 자기', 'ngủ bù', {'다': '밀린 잠을 잡니다', '고': '밀린 잠을 자고'}), ('영화 몰아 보기', 'xem phim liên tục', {'다': '영화를 몰아서 봅니다', '고': '영화를 몰아서 보고'}),
        ('집 정리', 'dọn dẹp nhà cửa', {'다': '집을 정리합니다', '고': '집을 정리하고'}), ('요리해 먹기', 'nấu những món mình thích', {'다': '좋아하는 음식을 해 먹습니다', '고': '좋아하는 음식을 해 먹고'})]
HDAYS = O(('사흘', 'ba ngày'), ('일주일', 'một tuần'), ('열흘', 'mười ngày'))
HWHY = [('쉬고 싶어서', 'vì tôi muốn nghỉ ngơi thật sự', {'해서': '제대로 쉬고 싶어서'}), ('사람 많은 곳이 싫어서', 'vì tôi không thích nơi đông người', {'해서': '사람이 많은 곳을 좋아하지 않아서'}),
        ('돈을 아끼려고', 'vì tôi muốn tiết kiệm tiền', {'해서': '돈을 아끼고 싶어서'})]
topic('staycation', '여행·출장', '집에서 보내는 휴가', 'Kỳ nghỉ vừa rồi anh/chị đã làm gì? Nếu ở nhà thì hãy kể về kỳ nghỉ đó.', '지난 휴가에 무엇을 했나요? 집에 있었다면 그 휴가 이야기를 해 주세요.',
  [('days', '며칠 쉬었나요?', HDAYS), ('why', '왜 집에 있었나요?', HWHY), ('act', '집에서 주로 무엇을 했나요?', HACT), ('who', '누구와 쉬었나요?', WHO)],
  [('Kỳ nghỉ vừa rồi, tôi ở nhà.', '지난 휴가에 저는 집에 있었습니다.'),
   ('Tôi nghỉ {days}.', '{days} 동안 쉬었습니다.'),
   ('Tôi ở nhà {why}.', '{why:해서} 집에 있었습니다.'),
   ('Ở nhà, tôi thường {act}.', '집에서는 주로 {act:다}.'),
   ('Tôi thấy nghỉ ở nhà cũng rất thích.', '집에서 쉬는 것도 아주 좋다고 느꼈습니다.')],
  [('Nhiều người thích đi du lịch vào kỳ nghỉ, nhưng tôi lại thích ở nhà hơn.', '휴가 때 여행을 좋아하는 사람이 많지만, 저는 오히려 집에 있는 편을 더 좋아합니다.'),
   ('Kỳ nghỉ vừa rồi tôi được nghỉ {days} và tôi đã ở nhà suốt.', '지난 휴가에는 {days} 동안 쉬었고, 내내 집에 있었습니다.'),
   ('Tôi chọn ở nhà {why}.', '{why:해서} 집에 있기로 했습니다.'),
   ('Ở nhà, tôi {act}, và không phải lo về công việc.', '집에서 {act:고}, 일 걱정은 하지 않았습니다.'),
   ('Tôi thường nghỉ ở nhà {who}.', '보통 {who} 집에서 쉽니다.'),
   ('Nhờ vậy, khi đi làm lại, tôi thấy mình có thêm nhiều năng lượng.', '덕분에 다시 출근했을 때 기운이 훨씬 많이 났습니다.')])

KSEASON = O(('봄', 'mùa xuân'), ('여름', 'mùa hè'), ('가을', 'mùa thu'), ('겨울', 'mùa đông'))
KPLACE = O(('경복궁', 'cung Gyeongbok'), ('남산', 'núi Namsan'), ('한강', 'sông Hàn'), ('제주도', 'đảo Jeju'), ('부산 해운대', 'bãi biển Haeundae ở Busan'))
KFOOD = O(('김치', 'kim chi'), ('비빔밥', 'cơm trộn bibimbap'), ('불고기', 'bulgogi'), ('삼계탕', 'gà hầm sâm'), ('떡볶이', 'bánh gạo cay tteokbokki'))
KTRAIT = O(('친절한 사람들', 'người dân thân thiện'), ('편리한 교통', 'giao thông tiện lợi'), ('빠른 인터넷', 'internet nhanh'), ('안전한 밤거리', 'đường phố an toàn vào ban đêm'))
topic('korea', '나라 소개', '한국 소개', 'Anh/chị hãy giới thiệu về Hàn Quốc cho người chưa từng đến.', '한국에 와 본 적이 없는 사람에게 한국을 소개해 주세요.',
  [('season', '어느 계절을 가장 좋아하나요?', KSEASON), ('place', '어디를 추천하고 싶나요?', KPLACE), ('food', '어떤 음식을 권하고 싶나요?', KFOOD), ('trait', '한국의 좋은 점은 무엇인가요?', KTRAIT)],
  [('Hàn Quốc có bốn mùa.', '한국에는 사계절이 있습니다.'),
   ('Tôi thích {season} nhất.', '저는 {season}[을/를] 가장 좋아합니다.'),
   ('Nếu đến Hàn Quốc, bạn nên đi {place}.', '한국에 오면 {place}에 가 보세요.'),
   ('Bạn cũng nên ăn thử {food}.', '{food}도 꼭 먹어 보세요.'),
   ('Hàn Quốc nổi tiếng về {trait}.', '한국은 {trait}[으로/로] 유명합니다.')],
  [('Hàn Quốc là một đất nước có bốn mùa rõ rệt, và mỗi mùa đều có vẻ đẹp riêng.', '한국은 사계절이 뚜렷한 나라이고, 계절마다 아름다움이 다릅니다.'),
   ('Trong bốn mùa, tôi thích {season} nhất vì phong cảnh rất đẹp.', '사계절 가운데 저는 {season}[을/를] 가장 좋아하는데, 풍경이 아주 아름답기 때문입니다.'),
   ('Nếu bạn đến Hàn Quốc lần đầu, tôi muốn giới thiệu {place}.', '한국에 처음 오신다면 {place}[을/를] 소개하고 싶습니다.'),
   ('Về ẩm thực, bạn nhất định phải thử {food}.', '음식으로는 {food}[을/를] 꼭 드셔 보셔야 합니다.'),
   ('Điều người nước ngoài thường khen về Hàn Quốc là {trait}.', '외국인들이 한국에 대해 자주 칭찬하는 것은 {trait}입니다.'),
   ('Tôi hy vọng một ngày nào đó được đón bạn ở Hàn Quốc.', '언젠가 한국에서 맞이할 수 있기를 바랍니다.')])
