"""새 프롬프트 형식 L2 회화 — 주제 「흥미·취미」 10편. Claude 가 쓴 밑글(2026-12-03). 절벽 L1·L2 에서 회화에 아직 안 나온 낱말을 넣음.
친구끼리는 tui·bạn. {anh} = 남자판 anh · 여자판 chị."""
EP = {
'hobby_01': ['nghe hoài', 'thật ra', 'có vẻ', 'ghiền', 'tất cả'],
'hobby_02': ['thức tới sáng', 'thú vị', 'cuối cùng', 'đừng kể', 'chắc chắn'],
'hobby_03': ['tham gia', 'sẵn sàng', 'làm sao', 'hết hơi', 'từ từ'],
'hobby_04': ['vô bếp', 'đơn giản', 'cẩn thận', 'nêm', 'thành công'],
'hobby_05': ['lựa chọn', 'tập trung', 'đứng yên', 'có lẽ', 'sáng tạo'],
'hobby_06': ['như cũ', 'thay đổi', 'suy nghĩ', 'quyết định', 'hy vọng'],
'hobby_07': ['đàn', 'bao giờ', 'khó khăn', 'không thể', 'ráng'],
'hobby_08': ['mê', 'chắc chắn', 'tại sao', 'ghét', 'thức khuya'],
'hobby_09': ['chăm sóc', 'tắm nắng', 'vấn đề', 'cách', 'nếu như'],
'hobby_10': ['trải nghiệm', 'cuộc sống', 'thế giới', 'lý do', 'với lại'],
}
T = {
'hobby_01': """B|Bạn đeo tai nghe suốt ngày, nghe gì vậy?|하루 종일 이어폰을 끼고 있네, 뭘 들어?
A|Nhạc Việt. Tui nghe hoài một bài thôi.|베트남 노래. 한 곡만 계속 들어.
B|Một bài thôi hả? Hổng ngán sao?|한 곡만? 안 질려?
A|Hông. Thật ra tui nghe để học tiếng Việt.|아니. 사실 베트남어를 배우려고 듣는 거야.
B|Vậy bạn hiểu tất cả lời bài hát chưa?|그럼 가사는 전부 알아들어?
A|Hiểu được ba chữ: "anh", "em", "nhớ".|세 낱말은 알아들어. "오빠", "너", "보고 싶다".
B|Ha ha, bài nào cũng có ba chữ đó hết.|하하, 그 세 낱말은 노래마다 다 있어.
A|Vậy là tui hiểu được tất cả nhạc Việt rồi.|그럼 나는 베트남 노래를 전부 알아듣는 거네.
B|Có vẻ bạn ghiền nhạc buồn ha.|너는 슬픈 노래에 빠진 것 같네.
A|Ừ, nhạc buồn hát chậm, dễ nghe hơn.|응, 슬픈 노래는 천천히 불러서 듣기가 더 쉬워.
B|Vậy để tui gởi cho bạn mấy bài nữa.|그럼 내가 몇 곡 더 보내 줄게.
A|Gởi đi. Mà nhớ lựa bài nào có "anh", "em", "nhớ" nha.|보내 줘. 근데 "오빠", "너", "보고 싶다"가 있는 걸로 골라 줘.""",
'hobby_02': """A|Sao mắt bạn đỏ vậy? Khóc hả?|눈이 왜 그렇게 빨개? 울었어?
B|Đâu có. Tối qua tui coi phim, thức tới sáng.|아니야. 어젯밤에 드라마를 보느라 아침까지 안 잤어.
A|Phim gì mà thú vị dữ vậy?|무슨 드라마인데 그렇게 재미있어?
B|Phim bác sĩ. Coi một tập là hổng ngừng được.|의사 드라마. 한 편을 보면 멈출 수가 없어.
A|Vậy cuối cùng hai người chính có thương nhau hông?|그래서 결국 주인공 둘은 서로 좋아하게 돼?
B|Ủa, bạn cũng coi phim đó hả?|어, 너도 그 드라마를 봐?
A|Tui coi tới tập năm rồi.|나는 5화까지 봤어.
B|Vậy đừng kể nha, tui mới coi tới tập mười.|그럼 말하지 마, 나는 이제 10화까지 봤어.
A|Ủa, bạn coi nhiều hơn tui mà. Bạn mới là người đừng kể.|어, 네가 나보다 많이 봤잖아. 말하면 안 되는 사람은 너지.
B|Ờ ha. Mà tập tám chắc chắn bạn sẽ khóc.|아 참. 근데 8화에서는 너 틀림없이 울 거야.
A|Trời ơi, đã nói đừng kể mà!|아이고, 말하지 말라니까!
B|Tui đâu có kể. Tui chỉ nói bạn nhớ chuẩn bị khăn giấy thôi.|말한 게 아니야. 휴지를 준비하라고만 한 거지.""",
'hobby_03': """B|Em muốn tham gia nhóm chạy bộ hả?|달리기 모임에 들어오고 싶다고요?
A|Dạ. Sáng mai em tới được hông anh?|네. 내일 아침에 가도 돼요?
B|Được chứ. Năm giờ sáng ở công viên nha.|그럼요. 새벽 5시에 공원에서 봐요.
A|Năm giờ lận hả? Sớm dữ vậy?|5시나요? 그렇게 일찍요?
B|Chạy sớm cho mát. Em sẵn sàng chưa?|시원할 때 뛰려고요. 준비됐어요?
A|Dạ sẵn sàng. Mà nhóm mình chạy mấy cây số?|네, 준비됐어요. 그런데 우리 모임은 몇 킬로를 뛰어요?
B|Mười cây thôi.|10킬로만요.
A|Mười cây? Em mới chạy được hai cây là hết hơi rồi.|10킬로요? 저는 2킬로만 뛰어도 숨이 차는데요.
B|Hổng sao, ai mới vô cũng vậy.|괜찮아요, 처음 온 사람은 다 그래요.
A|Vậy làm sao em theo kịp mọi người?|그럼 제가 어떻게 다른 분들을 따라가요?
B|Từ từ. Em chạy hai cây, rồi ngồi giữ nước cho cả nhóm.|천천히 해요. 2킬로를 뛰고 나서 앉아서 모임 물을 지켜요.
A|Dạ, giữ nước thì em làm được liền.|네, 물 지키는 건 당장 할 수 있어요.""",
'hobby_04': """A|Bữa nay bạn dạy tui nấu canh chua nha.|오늘 나한테 까인쭈어 끓이는 걸 가르쳐 줘.
B|Được. Vô bếp đi. Món này đơn giản lắm.|좋아. 부엌으로 와. 이 요리는 아주 간단해.
A|Trước tiên làm gì?|먼저 뭘 해?
B|Cắt cà chua với thơm. Cẩn thận con dao nha.|토마토랑 파인애플을 썰어. 칼 조심해.
A|Rồi. Giờ bỏ cá vô hả?|됐어. 이제 생선을 넣어?
B|Khoan, nước chưa sôi mà.|잠깐, 물이 아직 안 끓었잖아.
A|Sôi rồi nè. Nêm gì nữa?|이제 끓는다. 간은 뭘로 해?
B|Chút đường, chút nước mắm, chút me.|설탕 조금, 느억맘 조금, 타마린드 조금.
A|"Chút" là bao nhiêu?|"조금"이 얼마큼이야?
B|Thì… nêm tới khi nào thấy ngon.|그게… 맛있어질 때까지 넣는 거야.
A|Trời, vậy mà nói đơn giản. Để tui thử… Ủa, ngon thiệt!|아이고, 그런데 간단하다고 했어? 한번 먹어 볼게… 어, 진짜 맛있네!
B|Thấy chưa, thành công rồi đó. Lần sau bạn nấu, tui ngồi ăn.|거봐, 성공했잖아. 다음에는 네가 끓여, 나는 앉아서 먹을게.""",
'hobby_05': """A|Bạn biết chỗ nào chụp hình đẹp hông?|사진 찍기 좋은 곳을 알아?
B|Nhiều lắm. Bạn thích chụp gì?|많지. 뭘 찍는 걸 좋아해?
A|Tui thích chụp người đi đường.|나는 길 가는 사람들을 찍는 게 좋아.
B|Vậy ra chợ là lựa chọn số một.|그럼 시장이 첫 번째 선택이지.
A|Mà ở chợ đông quá, tui hổng tập trung được.|근데 시장은 사람이 너무 많아서 집중이 안 돼.
B|Vậy thì đứng yên một chỗ, chờ người ta đi qua.|그럼 한자리에 가만히 서서 사람들이 지나가기를 기다려.
A|Hay đó. Bạn chụp lâu chưa?|좋은 생각이다. 너는 사진 찍은 지 오래됐어?
B|Năm năm rồi. Mà có lẽ tui chụp con mèo nhiều hơn người.|5년 됐어. 근데 아마 사람보다 고양이를 더 많이 찍었을걸.
A|Sao vậy?|왜?
B|Tại con mèo hổng đòi coi lại hình.|고양이는 사진을 다시 보여 달라고 안 하니까.
A|Ha ha, vậy tui chụp bạn, bạn đừng đòi coi lại nha.|하하, 그럼 내가 너를 찍을 테니까 다시 보여 달라고 하지 마.
B|Thôi khỏi. Bạn sáng tạo quá, tui sợ.|됐어. 네가 너무 창의적이라 겁나.""",
'hobby_06': """B|Bữa nay {anh} uống như cũ hả?|오늘도 늘 드시던 걸로 드려요?
A|Khoan, bữa nay {anh} muốn thay đổi chút.|잠깐만요, 오늘은 좀 바꿔 보고 싶어요.
B|Dạ, vậy {anh} thử cà phê muối hông?|네, 그럼 소금 커피는 어떠세요?
A|Cà phê mà bỏ muối hả? Để {anh} suy nghĩ đã.|커피에 소금을 넣어요? 좀 생각해 볼게요.
B|Ngon lắm. Mặn mặn, béo béo.|맛있어요. 짭짤하고 고소해요.
A|Hay là cà phê trứng?|아니면 달걀 커피는요?
B|Cũng có. Hoặc cà phê dừa, mát lắm.|그것도 있어요. 아니면 코코넛 커피요, 시원해요.
A|Nhiều quá, {anh} hổng biết quyết định sao.|너무 많아서 어떻게 정해야 할지 모르겠어요.
B|Vậy em chọn giùm nha?|그럼 제가 골라 드릴까요?
A|Thôi… cho {anh} cà phê sữa đá như cũ đi.|아니에요… 그냥 늘 먹던 연유 커피로 주세요.
B|Dạ, em biết ngay mà. Tuần nào {anh} cũng nói muốn thay đổi.|네, 그럴 줄 알았어요. 매주 바꿔 보고 싶다고 하시잖아요.
A|Thì {anh} hy vọng tuần sau {anh} dám thử.|다음 주에는 용기가 나기를 바라는 거죠.""",
'hobby_07': """A|Bạn mua cây đàn ghi-ta hả?|기타를 샀어?
B|Ừ, tui mới học được một tuần.|응, 배운 지 일주일 됐어.
A|Đàn thử một bài cho tui nghe đi.|한 곡 쳐서 들려줘.
B|Thôi, tui đàn dở lắm.|아니야, 나 정말 못 쳐.
A|Hổng sao, đàn đi.|괜찮아, 쳐 봐.
B|Rồi nha… Sao, nghe được hông?|그럼 친다… 어때, 들을 만해?
A|Ờ… bài gì vậy?|어… 무슨 곡이야?
B|Bài "Chúc mừng sinh nhật" đó.|"생일 축하합니다"야.
A|Thiệt hả? Tui nghe không thể nào đoán ra.|진짜? 들어도 도저히 못 맞히겠던데.
B|Thấy chưa. Mấy ngón tay tui đau lắm, khó khăn ghê.|거봐. 손가락이 너무 아파, 진짜 힘들어.
A|Ráng lên. Bao giờ đàn được thì đàn trong sinh nhật tui nha.|힘내. 칠 수 있게 되면 내 생일에 쳐 줘.
B|Sinh nhật bạn tháng mấy? Chắc tui cần thêm ba năm.|네 생일이 몇 월이지? 아마 3년은 더 필요할 것 같은데.""",
'hobby_08': """B|Tối nay có đá banh, qua nhà tui coi hông?|오늘 밤에 축구 하는데, 우리 집에 와서 볼래?
A|Mấy giờ đá?|몇 시에 해?
B|Hai giờ sáng.|새벽 2시.
A|Hai giờ sáng? Tại sao trễ dữ vậy?|새벽 2시? 왜 그렇게 늦어?
B|Tại đá ở bên kia thế giới mà.|지구 반대편에서 하니까.
A|Bạn mê đá banh dữ ha.|너 축구를 엄청 좋아하는구나.
B|Mê chứ. Đội tui chắc chắn thắng.|좋아하지. 우리 팀이 틀림없이 이겨.
A|Lần trước bạn cũng nói vậy, rồi thua ba trái.|저번에도 그렇게 말했는데 세 골 차로 졌잖아.
B|Lần đó là tại trọng tài.|그때는 심판 때문이었어.
A|Tui ghét thức khuya lắm, mà thôi, qua coi với bạn.|나는 밤새우는 걸 정말 싫어하는데, 됐다, 가서 같이 볼게.
B|Được đó. Tui mua sẵn đồ ăn rồi.|좋아. 먹을 건 미리 사 놨어.
A|Vậy tui tới để ăn, bạn lo coi đá banh đi.|그럼 나는 먹으러 가는 거야, 축구는 네가 봐.""",
'hobby_09': """A|Cô ơi, cây này con mua tuần trước, giờ lá vàng hết rồi.|아주머니, 이 화분을 지난주에 샀는데 잎이 다 노래졌어요.
B|Đưa cô coi. Con chăm sóc nó sao?|어디 보자. 어떻게 돌봤어?
A|Dạ, ngày nào con cũng tưới nước ba lần.|네, 매일 물을 세 번씩 줬어요.
B|Trời đất, ba lần lận hả? Vấn đề là ở đó.|세상에, 세 번이나? 문제가 바로 그거야.
A|Ủa, tưới nhiều hổng tốt hả cô?|어, 많이 주면 안 좋아요?
B|Cây này một tuần tưới một lần thôi con.|이 화분은 일주일에 한 번만 주는 거야.
A|Chết, con tưởng nó khát nước.|아이고, 목마른 줄 알았어요.
B|Con có cho nó tắm nắng hông?|햇볕은 쬐어 줬어?
A|Dạ hông, con để trong phòng tắm cho mát.|아니요, 시원하라고 욕실에 뒀어요.
B|Thôi rồi. Để cô chỉ cách cứu nó.|큰일이네. 살리는 방법을 알려 줄게.
A|Dạ. Nếu như nó sống lại, con hứa hổng thương nó nhiều quá nữa.|네. 다시 살아나면 너무 많이 아끼지 않겠다고 약속할게요.
B|Ừ, thương vừa vừa thôi, cây mới sống được.|그래, 적당히 아껴야 화분이 살지.""",
'hobby_10': """B|Bạn đi được bao nhiêu nước rồi?|지금까지 몇 나라를 가 봤어?
A|Mười hai nước. Việt Nam là nước thứ mười ba.|열두 나라. 베트남이 열세 번째야.
B|Ghê vậy. Lý do gì mà bạn thích đi dữ vậy?|대단하다. 무슨 이유로 그렇게 다니는 걸 좋아해?
A|Tui muốn coi cuộc sống ở mỗi nơi khác nhau sao.|곳곳의 삶이 어떻게 다른지 보고 싶어서.
B|Vậy trải nghiệm nào nhớ nhứt?|그럼 제일 기억에 남는 경험은 뭐야?
A|Bị lạc đường ở đây, rồi một bà cụ dắt tui về tới khách sạn.|여기서 길을 잃었는데, 할머니 한 분이 호텔까지 데려다주신 일.
B|Dễ thương ghê. Bà có nói gì hông?|정말 다정하시다. 할머니가 뭐라고 하셨어?
A|Bà nói nhiều lắm, mà tui hiểu có một chữ "ăn".|말씀을 많이 하셨는데, 나는 "먹어" 한마디만 알아들었어.
B|Ha ha, chắc bà hỏi bạn ăn cơm chưa.|하하, 아마 밥은 먹었냐고 물으셨을 거야.
A|Ừ, với lại bà còn cho tui hai trái chuối.|응, 그리고 바나나도 두 개 주셨어.
B|Thế giới rộng vậy mà bạn nhớ nhứt là trái chuối hả?|세상이 그렇게 넓은데 제일 기억에 남는 게 바나나야?
A|Chuối ngon mà. Với lại hổng có nơi nào người ta tốt như vậy.|바나나가 맛있었거든. 그리고 사람들이 그렇게 친절한 곳은 어디에도 없었어.""",
}
