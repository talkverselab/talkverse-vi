"""새 프롬프트 형식 L3 회화 — 주제 「연애·남녀 관계」 7편. Claude 가 쓴 밑글(2026-12-03). 한 줄 두세 문장까지, 16줄.
{a} = 학습자(A)를 가리키는 말(남자판 anh · 여자판 em), {b} = 상대(B)(남자판 em · 여자판 anh)."""
EP = {
'love_01': ['thắc mắc', 'tình cờ', 'để ý', 'thể hiện', 'nói thiệt', 'sự thật', 'chính xác', 'hẹn'],
'love_03': ['chờ đợi', 'giải thích', 'tai nạn', 'di chuyển', 'thông cảm', 'tức', 'phạt', 'xứng đáng'],
'love_05': ['ánh sáng', 'hình ảnh', 'xoay', 'tự nhiên', 'cảm nhận', 'chuyên nghiệp', 'biết đâu', 'giá trị'],
'love_06': ['coi chừng', 'bám', 'giật', 'tin tưởng', 'thoải mái', 'vượt', 'xung quanh', 'vô cùng'],
'love_07': ['im lặng', 'tưởng tượng', 'nghi ngờ', 'phức tạp', 'tâm lý', 'hợp lý', 'nói dối', 'hỏi thăm'],
'love_09': ['hiểu lầm', 'xuất hiện', 'anh chàng', 'theo dõi', 'bằng chứng', 'hoàn toàn', 'tính cách', 'chấp nhận'],
'love_10': ['kết thúc', 'quá khứ', 'hiện tại', 'tình yêu', 'ngôi sao', 'thề', 'cho dù', 'ước mơ'],
}
T = {
'love_01': """B|{A} ơi, {b} có một thắc mắc nhỏ. Sao tuần này ngày nào {a} cũng ghé quán vậy?|저기요, 작은 궁금증이 하나 있어요. 이번 주에는 왜 날마다 가게에 들르세요?
A|Thì… cà phê ở đây ngon mà. Với lại {a} tình cờ đi ngang thôi.|그게… 여기 커피가 맛있잖아요. 그리고 우연히 지나가던 길이었어요.
B|Tình cờ mà bảy ngày liền hả? {B} để ý thấy {a} toàn ngồi đúng một bàn.|우연인데 이레 내내요? 늘 똑같은 자리에만 앉으시는 걸 눈여겨봤어요.
A|Tại bàn đó… gần quầy, kêu nước cho dễ.|그 자리가… 계산대에 가까워서 주문하기 편해서요.
B|Vậy hả? Mà {a} kêu nước xong đâu có uống, cứ ngồi nhìn ra quầy hoài.|그래요? 그런데 주문하고는 안 마시고 계속 계산대 쪽만 보시던데요.
A|Trời, {b} thấy hết rồi hả? {A} thể hiện lộ quá ha.|세상에, 다 보셨어요? 제가 너무 티를 냈네요.
B|Lộ lắm. Mấy bạn làm chung còn hỏi {b} là «khách quen của ai vậy».|엄청요. 같이 일하는 친구들이 «누구 단골이야?» 하고 저한테 물어봤어요.
A|Thôi {a} nói thiệt nha. {A} ghé là để gặp {b} đó.|그럼 솔직하게 말할게요. 당신을 보려고 들른 거예요.
B|{B} cũng đoán vậy, mà muốn nghe sự thật từ {a} cơ.|저도 그렇게 짐작했는데, 직접 사실대로 듣고 싶었어요.
A|Vậy… {b} có phiền hông?|그럼… 불편하지는 않으세요?
B|Hổng phiền. Chỉ là {a} uống cà phê nhiều quá, {b} lo {a} mất ngủ.|불편하지 않아요. 다만 커피를 너무 많이 드셔서 잠을 못 주무실까 봐 걱정돼요.
A|Chính xác là tối nào {a} cũng thức tới hai giờ sáng.|정확히 말하면 밤마다 새벽 2시까지 깨어 있어요.
B|Thấy chưa. Vậy từ mai {a} đừng kêu cà phê nữa.|거봐요. 그럼 내일부터는 커피를 시키지 마세요.
A|Vậy {a} lấy cớ gì để ghé đây?|그럼 저는 무슨 핑계로 여기에 들러요?
B|Khỏi cần cớ. Sáu giờ {b} tan ca, {a} hẹn {b} đi ăn tối là được.|핑계는 필요 없어요. 저는 6시에 일이 끝나니까 저녁 먹자고 약속을 잡으시면 돼요.
A|Thiệt hả? Vậy là bảy ly cà phê của {a} hổng uổng rồi!|정말요? 그럼 제가 마신 커피 일곱 잔이 헛되지 않았네요!""",
'love_03': """B|{A} tới rồi hả? {B} chờ đợi ở đây bốn mươi phút rồi đó.|이제 오셨어요? 저 여기서 40분을 기다렸어요.
A|{A} xin lỗi {b} nhiều lắm. Cho {a} giải thích một chút nha.|정말 미안해요. 잠깐만 설명할게요.
B|{B} nghe nè. Mà đừng nói là tại kẹt xe nha, lý do đó {b} nghe hoài rồi.|들을게요. 그런데 길이 막혀서라고는 하지 마세요. 그 핑계는 너무 많이 들었어요.
A|Hổng phải kẹt xe. Trên đường có một vụ tai nạn nhỏ, xe hổng di chuyển được.|길이 막힌 게 아니에요. 오는 길에 작은 사고가 나서 차들이 움직이지 못했어요.
B|Tai nạn hả? {A} có sao hông?|사고요? 다친 데는 없어요?
A|{A} hổng sao. Có một cô làm đổ nguyên giỏ trái cây ra đường, {a} xuống lượm phụ.|저는 괜찮아요. 어떤 아주머니가 과일 바구니를 길에 통째로 쏟으셔서 제가 내려서 줍는 걸 도왔어요.
B|Thiệt hả? Nghe giống trong phim quá.|정말요? 꼭 영화 같은 이야기네요.
A|Thiệt mà. Cô còn cho {a} hai trái xoài nè, {b} coi.|진짜예요. 아주머니가 망고 두 개도 주셨어요. 보세요.
B|Có xoài thiệt ha. Vậy thì {b} thông cảm được.|정말 망고가 있네요. 그럼 이해할 수 있어요.
A|{B} hết tức chưa?|이제 화가 풀렸어요?
B|Hết một nửa. Nửa còn lại là tại {a} hổng nhắn cho {b} một tiếng.|반은 풀렸어요. 나머지 반은 저한테 문자 한 통 안 보내셔서예요.
A|Tại tay {a} dơ quá, toàn là nước xoài, hổng cầm điện thoại được.|손이 너무 더러웠어요. 온통 망고즙이라 휴대폰을 잡을 수가 없었어요.
B|Thôi được. Nhưng {a} vẫn bị phạt nha.|알았어요. 그래도 벌은 받으셔야 해요.
A|Phạt gì {a} cũng chịu, {b} xứng đáng được vậy mà.|어떤 벌이든 받을게요. 당신은 그럴 자격이 있어요.
B|Vậy {a} gọt hai trái xoài này cho {b} ăn liền đi.|그럼 이 망고 두 개를 지금 바로 깎아 주세요.
A|Trời, phạt kiểu này thì ngày nào {a} cũng muốn trễ!|세상에, 이런 벌이라면 날마다 늦고 싶네요!""",
'love_05': """B|{A} ơi, chụp giùm {b} một tấm ở đây được hông? Ánh sáng chỗ này đẹp quá.|저기요, 여기서 사진 한 장만 찍어 주실 수 있어요? 여기 빛이 정말 예뻐서요.
A|Được chứ. {B} đứng sát vô tường vàng đó đi, hình ảnh sẽ nổi hơn.|그럼요. 저 노란 벽에 바짝 붙어 서세요. 사진이 더 살아날 거예요.
B|Vầy được chưa? {B} hổng biết để tay ở đâu hết.|이러면 돼요? 손을 어디에 둬야 할지 모르겠어요.
A|{B} xoay người qua trái một chút. Tay thì cầm nón là tự nhiên liền.|몸을 왼쪽으로 조금만 돌려 보세요. 손은 모자를 잡으면 금방 자연스러워져요.
B|Nghe {a} nói giống người chụp hình chuyên nghiệp ghê.|말씀하시는 게 꼭 전문 사진가 같아요.
A|Đâu có, {a} chỉ chụp cho vui thôi. Mà {a} cảm nhận được chỗ nào lên hình đẹp.|아니에요, 그냥 재미로 찍어요. 그래도 어디가 사진이 잘 나오는지는 느낌으로 알아요.
B|Vậy chụp nhiều nhiều nha, biết đâu được một tấm đẹp.|그럼 많이 찍어 주세요. 예쁜 사진이 한 장쯤 나올지도 모르니까요.
A|Xong rồi nè. {A} chụp mười tấm, {b} coi thử đi.|다 됐어요. 열 장을 찍었으니까 한번 보세요.
B|Trời ơi, tấm nào cũng đẹp hết! {B} chưa bao giờ có hình đẹp vầy.|세상에, 다 예뻐요! 이렇게 예쁜 사진은 처음이에요.
A|Tại người trong hình đẹp sẵn rồi, {a} chỉ bấm nút thôi.|사진 속 사람이 원래 예뻐서 그래요. 저는 버튼만 눌렀어요.
B|{A} khéo nói quá. Vậy {b} phải trả công sao đây?|말씀을 참 잘하시네요. 그럼 제가 어떻게 보답해야 할까요?
A|Khỏi cần. À mà… {b} chụp lại cho {a} một tấm được hông?|안 그러셔도 돼요. 아 그런데… 저도 한 장 찍어 주실 수 있어요?
B|Được. Mà {b} nói trước, {b} chụp dở lắm đó.|좋아요. 그런데 미리 말씀드리면 저는 사진을 정말 못 찍어요.
A|Hổng sao, dở cũng có giá trị kỷ niệm.|괜찮아요. 못 찍어도 추억으로는 값진 거예요.
B|Xong rồi. Ủa, sao hình chỉ có cái nón với nửa cái đầu {a} vậy?|다 됐어요. 어, 왜 사진에 모자랑 머리 반쪽만 나왔죠?
A|Vậy là {b} nợ {a} một tấm. Mai mình gặp lại ở đây chụp tiếp nha!|그럼 저한테 한 장 빚지신 거예요. 내일 여기서 다시 만나서 또 찍어요!""",
'love_06': """B|Lên xe đi {a}. Lần đầu ngồi xe máy hả? Coi chừng cái ống bô, nóng lắm.|타세요. 오토바이는 처음 타 보세요? 배기통을 조심하세요, 아주 뜨거워요.
A|Lần đầu luôn. {A} nên bám vô đâu cho chắc?|완전히 처음이에요. 어디를 꽉 잡아야 안전해요?
B|Bám vô cái tay nắm phía sau, hay bám vô vai {b} cũng được.|뒤에 있는 손잡이를 잡으시거나 제 어깨를 잡으셔도 돼요.
A|Vậy {a} bám vai nha. Mà {b} chạy chậm chậm thôi, {a} hơi sợ.|그럼 어깨를 잡을게요. 그런데 천천히 가 주세요. 좀 무서워요.
B|Yên tâm, {b} chạy xe mười năm rồi. {A} cứ tin tưởng {b}.|걱정 마세요, 저는 오토바이를 10년 탔어요. 저를 믿으세요.
A|Ối! Sao xe giật mạnh vậy?|으악! 왜 이렇게 오토바이가 확 튀어 나가요?
B|Tại {a} ngồi cứng quá đó. {A} ngồi thoải mái đi, đừng gồng người.|너무 굳어서 앉으셔서 그래요. 편하게 앉으세요, 몸에 힘을 주지 말고요.
A|Thoải mái sao được, xung quanh toàn xe là xe!|어떻게 편하게 앉아요, 둘레가 온통 오토바이인데!
B|Ở Sài Gòn là vậy đó. Một lát là {a} quen liền.|사이공은 원래 그래요. 조금만 있으면 금방 익숙해지실 거예요.
A|Khoan, {b} định vượt chiếc xe buýt đó hả? Đừng nha!|잠깐, 저 버스를 앞지르려는 거예요? 그러지 마세요!
B|Hổng vượt thì tối mới tới nơi. {A} nhắm mắt lại đi cho đỡ sợ.|앞지르지 않으면 밤이 돼야 도착해요. 덜 무섭게 눈을 감고 계세요.
A|Nhắm mắt còn sợ hơn! … Ủa, qua rồi hả?|눈을 감으면 더 무서워요! … 어, 벌써 지나갔어요?
B|Qua rồi. Thấy chưa, có gì đâu.|지나갔어요. 보세요, 별것 아니잖아요.
A|Công nhận {b} chạy giỏi thiệt. Mà sao vai {b} run run vậy?|운전을 정말 잘하시는 건 인정해요. 그런데 어깨가 왜 이렇게 떨려요?
B|Tại {a} bóp vai {b} đau vô cùng đó!|어깨를 너무 세게 쥐셔서 엄청나게 아파서요!
A|Chết, xin lỗi {b}! Vậy lượt về {a} bám tay nắm, {b} khỏi bị đau nữa.|이런, 미안해요! 그럼 돌아갈 때는 손잡이를 잡을게요. 이제 안 아프실 거예요.""",
'love_07': """A|{B} ơi, tối qua {a} nhắn mà {b} im lặng luôn. {A} lo quá trời.|저기, 어젯밤에 문자를 보냈는데 아무 말이 없었잖아요. 정말 많이 걱정했어요.
B|{B} xin lỗi. Tối qua có chuyện hơi phức tạp một chút.|미안해요. 어젯밤에 좀 복잡한 일이 있었어요.
A|Chuyện gì vậy? {A} nằm tưởng tượng ra đủ thứ hết.|무슨 일이요? 누워서 온갖 상상을 다 했어요.
B|{A} tưởng tượng ra cái gì?|무슨 상상을 하셨는데요?
A|Thì… {a} nghĩ là {b} giận {a}, hay là {b} có người khác rồi.|그게… 저한테 화가 났거나 다른 사람이 생긴 줄 알았어요.
B|Trời đất, {a} nghi ngờ {b} vậy luôn hả?|세상에, 저를 그렇게까지 의심하셨어요?
A|Đâu phải nghi ngờ. Tại {a} hay lo, tâm lý {a} yếu lắm.|의심한 게 아니에요. 제가 걱정이 많아서 그래요. 마음이 아주 약하거든요.
B|Sự thật thì đơn giản lắm. Điện thoại {b} rớt vô nồi canh.|사실은 아주 단순해요. 제 휴대폰이 국 냄비에 빠졌어요.
A|Hả? Nồi canh? Sao lại rớt vô đó được?|네? 국 냄비요? 어쩌다 거기에 빠져요?
B|{B} vừa nấu ăn vừa đọc tin nhắn của {a}, cười một cái là tuột tay.|요리하면서 보내신 문자를 읽다가 웃는 바람에 손에서 미끄러졌어요.
A|Vậy là tại tin nhắn của {a} hả?|그럼 제 문자 때문이에요?
B|Chứ còn ai nữa. Sáng nay {b} mới mượn được điện thoại của má.|그럼 누구 때문이겠어요. 오늘 아침에야 엄마 휴대폰을 빌릴 수 있었어요.
A|Nghe cũng hợp lý. Mà {b} hổng nói dối {a} chứ?|듣고 보니 말이 되네요. 그런데 거짓말하는 건 아니죠?
B|{A} tới nhà {b} mà coi, điện thoại còn nằm trong hũ gạo kìa.|우리 집에 와서 보세요. 휴대폰이 아직 쌀통 안에 들어 있어요.
A|Thôi {a} tin rồi. Vậy má {b} có hỏi thăm gì về {a} hông?|됐어요, 믿을게요. 그럼 어머니가 저에 대해 뭐라고 물어보시지는 않았어요?
B|Có. Má hỏi «đứa nào nhắn mà làm con tui nấu hư nồi canh vậy»!|물어보셨어요. «누가 문자를 보냈길래 우리 애가 국을 다 망쳤냐»고요!""",
'love_09': """A|{B} ơi, {a} hỏi cái này, {b} đừng giận nha.|저기, 뭐 하나 물어볼게요. 화내지 마세요.
B|{A} hỏi đi. Sao mặt {a} nghiêm vậy?|물어보세요. 왜 그렇게 표정이 심각해요?
A|Chiều qua {a} thấy {b} đi với một {anh} cao cao, cười nói vui lắm.|어제 오후에 키가 큰 어떤 사람이랑 같이 걸으면서 아주 즐겁게 웃고 이야기하는 걸 봤어요.
B|Chiều qua hả? À… vậy là {a} theo dõi {b} đó hả?|어제 오후요? 아… 그럼 저를 따라다니신 거예요?
A|Đâu có! {A} tình cờ đi ngang, rồi tự nhiên hai người xuất hiện trước mặt.|아니에요! 우연히 지나가는데 갑자기 두 사람이 눈앞에 나타났어요.
B|Rồi {a} nghĩ gì?|그래서 무슨 생각을 하셨어요?
A|{A} hổng muốn nghĩ bậy, mà trong lòng cứ khó chịu hoài.|나쁜 쪽으로 생각하고 싶지 않았는데 마음이 계속 불편했어요.
B|{A} hiểu lầm hoàn toàn rồi. Người đó là {anh} họ của {b}, mới ở quê lên.|완전히 오해하셨어요. 그 사람은 제 사촌이에요. 고향에서 막 올라왔어요.
A|{Anh} họ hả? Thiệt hông đó?|사촌이요? 정말이에요?
B|{A} cần bằng chứng hả? Nè, hình cả nhà chụp hồi Tết, đứng kế {b} đó.|증거가 필요하세요? 자, 설에 온 가족이 찍은 사진이에요. 제 옆에 서 있잖아요.
A|Ờ ha, giống {b} thiệt. {A} xin lỗi, {a} tệ quá.|아 그렇네요, 정말 닮았어요. 미안해요, 제가 너무 못났어요.
B|Hổng sao. Tính cách {a} là vậy, có gì là hỏi liền, {b} thích vậy hơn.|괜찮아요. 원래 성격이 그러시잖아요. 무슨 일이 있으면 바로 묻는 것, 저는 그게 더 좋아요.
A|Vậy là {b} chấp nhận lời xin lỗi của {a} hả?|그럼 제 사과를 받아 주시는 거예요?
B|Chấp nhận. Mà còn một chuyện nữa {a} chưa biết.|받아 줄게요. 그런데 아직 모르시는 일이 하나 더 있어요.
A|Chuyện gì nữa vậy?|또 무슨 일이요?
B|Hôm qua {b} đang kể về {a} cho người nhà nghe. Cuối tuần này cả nhà muốn gặp {a} đó!|어제 가족한테 당신 이야기를 하던 중이었어요. 이번 주말에 온 가족이 당신을 만나고 싶어 해요!""",
'love_10': """B|Mai {a} bay rồi ha. Chuyến đi của {a} kết thúc lẹ quá.|내일 비행기 타시네요. 여행이 너무 빨리 끝나 버렸어요.
A|Ừ. Mới đó mà một tháng rồi. {A} chưa muốn về chút nào.|네. 눈 깜짝할 사이에 한 달이 지났어요. 아직 조금도 돌아가고 싶지 않아요.
B|{B} cũng vậy. Tối nay trời nhiều sao ghê, {a} coi kìa.|저도 그래요. 오늘 밤은 별이 정말 많네요. 저기 보세요.
A|Đẹp thiệt. Ngôi sao sáng nhất kia tên gì vậy {b}?|정말 예뻐요. 저기 가장 밝은 별은 이름이 뭐예요?
B|{B} hổng biết. Mà từ nay {b} gọi nó là sao của {a} nha.|저도 몰라요. 그래도 이제부터 저 별을 당신 별이라고 부를게요.
A|Vậy mỗi lần nhìn lên là {b} nhớ tới {a} hả?|그럼 올려다볼 때마다 제 생각을 하는 거예요?
B|Ừ. Cho dù {a} ở xa, mình vẫn nhìn chung một bầu trời mà.|네. 멀리 계셔도 우리는 같은 하늘을 보고 있잖아요.
A|{B} nói làm {a} muốn khóc quá.|그렇게 말하니까 눈물이 나려고 해요.
B|Đừng khóc. {B} hổng muốn mình thành chuyện quá khứ đâu.|울지 마세요. 저는 우리가 지나간 일이 되는 게 싫어요.
A|{A} cũng vậy. Hiện tại {a} chưa hứa được nhiều, nhưng {a} thề là sẽ quay lại.|저도 그래요. 지금은 많은 걸 약속할 수 없지만 꼭 돌아오겠다고 맹세해요.
B|Chừng nào {a} quay lại?|언제 돌아오세요?
A|Tết này. {A} đặt vé rồi, chỉ là chưa nói với {b} thôi.|이번 설에요. 표를 이미 예매했는데 아직 말을 안 했을 뿐이에요.
B|Thiệt hả? Sao {a} giấu {b}?|정말요? 왜 저한테 숨기셨어요?
A|Tại {a} muốn coi {b} có buồn hông. Giờ thì {a} biết rồi.|제가 가면 슬퍼하는지 보고 싶었어요. 이제는 알겠네요.
B|{A} kỳ quá! Làm {b} buồn cả tuần nay.|너무해요! 저는 이번 주 내내 슬펐단 말이에요.
A|Xin lỗi {b}. Tình yêu mà, ai cũng có lúc hơi khờ. Tết {a} đền cho {b} gấp đôi nha!|미안해요. 사랑이잖아요, 누구나 조금 바보 같을 때가 있죠. 설에 두 배로 갚을게요!""",
}

# ── 12-03 밤 2차: 남은 상황 3편(love_02·04·08). Claude 가 씀. love_08 은 친구끼리 tui·bạn. ──
EP.update({
'love_02': ['hẹn hò', 'địa điểm', 'không khí', 'hoàn hảo', 'phương án', 'lo lắng', 'động vật', 'tận hưởng'],
'love_04': ['phụ nữ', 'ý nghĩa', 'yêu thích', 'trái tim', 'cửa hàng', 'duy nhất', 'thuyết phục', 'bất kỳ'],
'love_08': ['thực sự', 'cảm xúc', 'hiền lành', 'tỉnh táo', 'đáng lẽ', 'năn nỉ', 'ế', 'hết sức'],
})
T.update({
'love_02': """A|{B} ơi, chủ nhật này mình đi đâu? Lần đầu hẹn hò nên {a} hơi lo lắng.|저기, 이번 일요일에 우리 어디 갈까요? 첫 데이트라서 좀 걱정돼요.
B|{B} cũng vậy. {A} có địa điểm nào trong đầu chưa?|저도 그래요. 생각해 둔 장소가 있어요?
A|{A} có ba phương án. Một là quán cà phê trên tầng thượng, không khí lãng mạn lắm.|세 가지 안이 있어요. 첫째는 옥상에 있는 카페예요. 분위기가 아주 낭만적이에요.
B|Nghe được đó. Nhưng {b} sợ độ cao, lên đó là {b} chỉ nhìn xuống đất thôi.|괜찮게 들리네요. 그런데 저는 높은 곳이 무서워서 거기 올라가면 바닥만 볼 거예요.
A|Vậy phương án hai, đi coi phim. Đang có phim tình cảm mới ra.|그럼 둘째 안으로 영화를 보러 가요. 새로 나온 멜로 영화가 있어요.
B|Coi phim thì hai tiếng ngồi im, đâu có nói chuyện được.|영화를 보면 두 시간 동안 가만히 앉아 있어야 해서 이야기를 못 하잖아요.
A|Cũng đúng. Còn phương án ba, {a} nói ra sợ {b} cười.|그것도 맞네요. 셋째 안은 말하면 웃으실까 봐 걱정이에요.
B|{A} nói đi, {b} hứa hổng cười.|말해 보세요. 안 웃겠다고 약속할게요.
A|Sở thú. {A} thích coi động vật lắm, nhất là voi với mấy con khỉ.|동물원이요. 저는 동물 구경을 정말 좋아해요. 특히 코끼리랑 원숭이를요.
B|Thiệt hả? {B} cũng mê sở thú! Hồi nhỏ tuần nào ba cũng dẫn {b} đi coi chim.|정말요? 저도 동물원을 아주 좋아해요! 어릴 때는 아빠가 매주 새를 보여 주러 데려가셨어요.
A|Vậy là hoàn hảo rồi. Mình đi buổi sáng cho mát, rồi ăn trưa gần đó.|그럼 완벽하네요. 시원하게 아침에 가고 점심은 그 근처에서 먹어요.
B|Được. Mà {a} đừng mặc đồ đẹp quá nha, đi bộ nhiều lắm đó.|좋아요. 그런데 옷을 너무 차려입지는 마세요. 아주 많이 걸어야 해요.
A|Rồi, {a} mang giày thể thao. Bữa đó mình cứ tận hưởng thôi, khỏi lo gì hết.|알겠어요, 운동화를 신을게요. 그날은 아무 걱정 말고 그냥 즐겨요.
B|Mà {a} đảm bảo là hổng sợ con gì hết hả?|그런데 정말 무서워하는 동물이 하나도 없어요?
A|Đôi khi {a} hơi sợ con tê giác. Nó nhìn {a} giống như {a} thiếu tiền nó vậy.|가끔 코뿔소가 좀 무서워요. 꼭 제가 돈을 떼먹은 것처럼 저를 쳐다봐요.
B|Vậy tới chuồng tê giác {b} nắm tay {a} cho đỡ sợ. Coi như có lý do rồi nha!|그럼 코뿔소 우리에 가면 덜 무섭게 제가 손을 잡아 줄게요. 이제 핑계가 생겼네요!""",
'love_04': """B|Chào {a}. {A} tìm quà cho ai vậy? Cửa hàng {b} có đủ thứ hết.|어서 오세요. 누구한테 줄 선물을 찾으세요? 우리 가게에는 없는 게 없어요.
A|{A} tìm quà sinh nhật cho mẹ. Mà {a} hổng biết phụ nữ lớn tuổi thích gì.|엄마 생신 선물을 찾고 있어요. 그런데 나이 드신 여자분들이 뭘 좋아하시는지 모르겠어요.
B|Mẹ {a} có màu nào yêu thích hông?|어머니께서 좋아하시는 색이 있어요?
A|Hình như màu tím. Mẹ có cái váy tím mặc hoài luôn.|보라색인 것 같아요. 엄마한테 보라색 치마가 있는데 늘 입으세요.
B|Vậy {a} coi cái khăn lụa này. Màu sắc nhẹ nhàng, hợp với váy tím lắm.|그럼 이 비단 스카프를 보세요. 색이 은은해서 보라색 치마하고 아주 잘 어울려요.
A|Đẹp đó. Mà khăn thì mẹ {a} có nhiều rồi.|예쁘네요. 그런데 스카프는 엄마가 이미 많이 갖고 계세요.
B|Vậy cái hộp gỗ hình trái tim này thì sao? Bên trong để được nhẫn với bông tai.|그럼 이 하트 모양 나무 상자는 어때요? 안에 반지랑 귀걸이를 넣을 수 있어요.
A|Dễ thương ghê. Cái này có ý nghĩa gì đặc biệt hông?|정말 귀엽네요. 이건 무슨 특별한 뜻이 있어요?
B|Có chứ. Mỗi cái làm bằng một mảnh gỗ riêng, nên cái nào cũng là duy nhất.|있죠. 하나하나를 서로 다른 나무 조각으로 만들어서 어느 것이든 세상에 하나뿐이에요.
A|Nghe hay ha. Mà bốn trăm ngàn thì hơi mắc.|그럴듯하네요. 그런데 40만 동은 좀 비싸요.
B|{A} nghĩ coi, quà cho mẹ mà. Bất kỳ người mẹ nào nhận cũng cảm động hết.|생각해 보세요, 어머니께 드릴 선물이잖아요. 어느 어머니든 받으면 다 감동하세요.
A|{B} thuyết phục giỏi ghê. Vậy {b} có khắc tên lên được hông?|설득을 정말 잘하시네요. 그럼 이름을 새겨 줄 수 있어요?
B|Được, khắc miễn phí. {A} muốn khắc chữ gì?|그럼요, 공짜로 새겨 드려요. 무슨 글자를 새길까요?
A|Khắc là «Con thương mẹ». Mà khắc tiếng Việt thì mẹ {a} đọc hổng hiểu.|«Con thương mẹ»라고 새겨 주세요. 그런데 베트남어로 새기면 엄마가 읽어도 모르실 거예요.
B|Vậy mới quý. Mẹ hỏi thì {a} gọi điện giải thích, vậy là có cớ nói chuyện với mẹ lâu hơn.|그래서 더 귀한 거예요. 어머니께서 물어보시면 전화로 설명해 드리세요. 그러면 어머니와 더 오래 이야기할 핑계가 생기잖아요.
A|Trời, {b} không chỉ bán quà mà còn bán luôn cảm xúc. {A} lấy hai cái!|세상에, 선물만 파는 게 아니라 감동까지 파시네요. 두 개 주세요!""",
'love_08': """A|Nè, tui kể bạn nghe chuyện này, mà bạn đừng nói ai nha.|있잖아, 이 얘기를 해 줄 테니까 아무한테도 말하지 마.
B|Sao, nghe hồi hộp vậy? Bạn thích ai rồi phải hông?|왜, 왜 이렇게 두근거리게 말해? 누구를 좋아하게 됐지?
A|Sao bạn biết? Tui chưa nói gì mà.|어떻게 알았어? 나 아직 아무 말도 안 했는데.
B|Nhìn mặt là biết. Dạo này bạn hay cười một mình như người đang mộng.|얼굴만 봐도 알아. 요즘 너는 꿈꾸는 사람처럼 혼자서 자주 웃잖아.
A|Thì... người ở lớp tiếng Việt. Hiền lành, nói chuyện nhẹ nhàng, cười lên như thiên thần vậy.|그게... 베트남어 반에 있는 사람이야. 착하고 말도 부드럽게 하고 웃으면 꼭 천사 같아.
B|Trời, tới mức thiên thần luôn. Vậy bạn nói với người ta chưa?|세상에, 천사라고까지 하네. 그래서 그 사람한테 말했어?
A|Chưa. Tui sợ nói ra rồi hai đứa hết làm bạn được luôn.|아직. 말했다가 둘이 친구로도 못 지내게 될까 봐 무서워.
B|Nỗi sợ đó ai cũng có. Nhưng bạn hổng nói thì người ta đâu có biết.|그런 두려움은 누구한테나 있어. 그래도 네가 말을 안 하면 그 사람은 모르잖아.
A|Tui biết. Mà thực sự mỗi lần đứng gần là trái tim tui đập loạn lên, nói hổng ra chữ.|알아. 그런데 정말로 가까이 설 때마다 심장이 마구 뛰어서 말이 한마디도 안 나와.
B|Vậy nhắn tin đi. Viết ra thì tỉnh táo hơn, cảm xúc cũng rõ hơn.|그럼 문자를 보내. 글로 쓰면 정신이 더 또렷해지고 마음도 더 분명해져.
A|Tui viết rồi xóa cả chục lần rồi. Đáng lẽ tui phải gửi từ tuần trước.|썼다가 지운 게 열 번도 넘어. 원래는 지난주에 보냈어야 했어.
B|Đưa điện thoại đây, tui bấm gửi giùm cho.|휴대폰 이리 줘, 내가 대신 보내기를 눌러 줄게.
A|Thôi thôi, tui năn nỉ bạn đó! Để tui tự làm.|안 돼, 안 돼, 제발 부탁이야! 내가 직접 할게.
B|Vậy tui cho bạn tới chủ nhật. Bạn mà hổng nói là ế tới già đó nha.|그럼 일요일까지 시간을 줄게. 네가 말을 안 하면 늙을 때까지 혼자야.
A|Rồi, tui sẽ cố hết sức. Mà lỡ người ta từ chối thì sao?|알았어, 있는 힘을 다해 볼게. 그런데 혹시 거절하면 어떡해?
B|Thì tui dẫn bạn đi ăn chè. Còn người ta gật đầu thì bạn dẫn tui đi, đằng nào tui cũng có chè ăn!|그럼 내가 너를 데리고 쩨를 먹으러 갈게. 그 사람이 좋다고 하면 네가 나를 데려가고. 어느 쪽이든 나는 쩨를 먹는 거지!""",
})
