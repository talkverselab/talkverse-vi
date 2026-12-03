"""새 프롬프트 형식 L2 회화 — 주제 「연애·남녀 관계」 10편. Claude 가 쓴 밑글(2026-12-03).
{a} = 학습자(A)를 가리키는 말(남자판 anh · 여자판 em), {b} = 상대(B)(남자판 em · 여자판 anh). {anh} = 남자판 anh · 여자판 chị."""
EP = {
'love_01': ['hỏi vậy thôi', 'rủ', 'từ chối', 'khờ quá', 'tới lượt'],
'love_02': ['sao cũng được', 'bữa nào cũng', 'miễn là', 'chịu thua', 'tính sẵn'],
'love_03': ['kẹt xe', 'ngủ quên', 'biết ngay mà', 'muốn chết', 'đền'],
'love_04': ['hổng biết nữa', 'người ta', 'dễ thương ghê', 'được đó', 'giùm'],
'love_05': ['chụp giùm', 'coi thử', 'thiệt hông', 'khéo nói', 'chụp chung'],
'love_06': ['nón bảo hiểm', 'hổng sao', 'vịn', 'chậm chậm thôi', 'sát rạt'],
'love_07': ['mất tiêu', 'lận', 'bự chảng', 'nói thiệt', 'hoài'],
'love_08': ['đừng nói ai', 'hèn chi', 'riết', 'từ từ', 'kiểu này'],
'love_09': ['nhờ', 'cho bất ngờ', 'ghen bậy', 'hổng sao', 'còn thấy vui'],
'love_10': ['lẹ ghê', 'mới đó mà', 'chút nào', 'giỡn thôi', 'chừng nào'],
}
T = {
'love_01': """B|{A} ơi, tối nay {a} rảnh hông?|오늘 저녁에 시간 있어요?
A|Rảnh. Có chuyện gì hả {b}?|있어요. 무슨 일 있어요?
B|Đâu có gì. {B} hỏi vậy thôi.|아니에요. 그냥 물어봤어요.
A|Ủa, hỏi vậy thôi hả? {A} tưởng {b} rủ đi ăn chứ.|어, 그냥 물어본 거예요? 밥 먹자고 하는 줄 알았는데요.
B|Thì… {b} cũng tính rủ đó.|그게… 사실 그러려고 했어요.
A|Vậy sao hổng nói luôn?|그럼 왜 바로 말하지 않았어요?
B|Tại {b} sợ {a} từ chối.|거절할까 봐요.
A|Khờ quá. {A} chờ {b} rủ cả tuần nay rồi.|바보같이. 일주일 내내 기다렸는데요.
B|Thiệt hả? Vậy bảy giờ nha, quán bún bò đầu hẻm.|정말요? 그럼 7시에요, 골목 어귀 분보 집에서.
A|Được. Mà ai trả tiền?|좋아요. 그런데 누가 내요?
B|Người rủ trả. Nhưng lần sau tới lượt {a} rủ đó.|부른 사람이 내죠. 대신 다음에는 그쪽이 부를 차례예요.
A|Vậy mai {a} rủ liền.|그럼 내일 바로 부를게요.""",
'love_02': """A|Chủ nhật này mình đi đâu đây {b}?|이번 일요일에 우리 어디 갈까요?
B|{B} sao cũng được. {A} chọn đi.|나는 아무 데나 좋아요. 골라 봐요.
A|Đi coi phim nha?|영화 보러 갈까요?
B|Coi phim thì đâu có nói chuyện được.|영화를 보면 얘기를 못 하잖아요.
A|Vậy đi cà phê?|그럼 카페에 갈까요?
B|Cà phê thì bữa nào cũng đi rồi.|카페는 맨날 가잖아요.
A|Vậy đi sở thú?|그럼 동물원은요?
B|Trời nắng lắm, {b} sợ đen.|햇볕이 너무 세서 탈까 봐요.
A|Ủa, vậy mà nói sao cũng được hả?|어, 그러면서 아무 데나 좋다고 했어요?
B|Thì sao cũng được, miễn là hổng phải ba chỗ đó.|아무 데나 좋아요, 그 세 군데만 아니면요.
A|Thôi, {a} chịu thua. {B} chọn đi.|됐어요, 내가 졌어요. 그쪽이 골라요.
B|Vậy đi ăn kem nha. {B} tính sẵn từ hôm qua rồi.|그럼 아이스크림 먹으러 가요. 사실 어제부터 정해 놨어요.""",
'love_03': """B|{A} tới trễ nửa tiếng rồi đó.|30분이나 늦었어요.
A|Xin lỗi {b}, kẹt xe quá trời luôn.|미안해요, 길이 엄청 막혔어요.
B|Kẹt xe hả? Sao tóc {a} còn ướt vậy?|길이 막혔다고요? 그런데 머리는 왜 젖어 있어요?
A|Ờ… tại {a} ngủ quên, mới gội đầu xong.|어… 사실 늦잠을 자서 방금 머리를 감고 나왔어요.
B|Biết ngay mà.|그럴 줄 알았어요.
A|{B} giận hả?|화났어요?
B|Giận chứ. Đứng chờ mỏi chân muốn chết.|화났죠. 서서 기다리느라 다리가 아파 죽겠어요.
A|Vậy để {a} đền. {B} muốn ăn gì cũng được.|그럼 내가 갚을게요. 먹고 싶은 건 뭐든 좋아요.
B|Gì cũng được hả? Nói rồi đó nha.|뭐든요? 말했어요.
A|Ừ, nói rồi.|네, 말했어요.
B|Vậy lẩu hải sản, loại mắc nhứt.|그럼 해물 전골, 제일 비싼 걸로요.
A|Lần sau {a} đặt ba cái đồng hồ báo thức luôn.|다음에는 알람을 세 개 맞춰야겠네요.""",
'love_04': """A|Em ơi, {anh} muốn mua quà cho một người bạn.|저기요, 친구한테 줄 선물을 사려고요.
B|Dạ, bạn bình thường hay bạn đặc biệt vậy {anh}?|네, 그냥 친구예요, 특별한 친구예요?
A|Ờ… bạn hơi đặc biệt.|어… 조금 특별한 친구요.
B|Em hiểu rồi. Người đó thích màu gì?|알겠어요. 그분은 무슨 색을 좋아하세요?
A|{Anh} hổng biết nữa.|모르겠어요.
B|Vậy thích ăn gì, {anh} biết hông?|그럼 뭘 즐겨 먹는지는 아세요?
A|Cũng hổng biết luôn.|그것도 몰라요.
B|Ủa, vậy {anh} biết gì về người ta?|어, 그럼 그분에 대해 뭘 아세요?
A|{Anh} biết người đó cười đẹp lắm.|웃는 게 정말 예쁘다는 건 알아요.
B|Trời ơi, dễ thương ghê. Vậy lấy cái móc khóa hình mặt cười này đi.|아이고, 귀여우셔라. 그럼 이 웃는 얼굴 열쇠고리로 하세요.
A|Được đó. Gói đẹp đẹp giùm {anh} nha.|좋네요. 예쁘게 포장해 주세요.
B|Dạ. Mà lần sau {anh} nhớ hỏi người ta thích màu gì nha.|네. 그리고 다음에는 무슨 색을 좋아하는지 꼭 물어보세요.""",
'love_05': """B|Bạn ơi, chụp giùm mình tấm hình được hông?|저기요, 사진 한 장 찍어 줄 수 있어요?
A|Được chứ. Đứng đó nha. Một, hai, ba!|그럼요. 거기 서 봐요. 하나, 둘, 셋!
B|Cho mình coi thử… Ủa, sao mất cái đầu rồi?|좀 볼게요… 어, 머리가 왜 잘렸어요?
A|Chết, xin lỗi. Để mình chụp lại.|아이고, 미안해요. 다시 찍을게요.
B|Lần này nhớ lấy luôn cái đầu nha.|이번에는 머리도 꼭 넣어 줘요.
A|Rồi. Cười lên đi. Đẹp lắm!|알았어요. 웃어 봐요. 좋아요!
B|Đẹp thiệt hông đó?|진짜 잘 나왔어요?
A|Thiệt. Tấm này hình đẹp, người cũng đẹp.|진짜요. 이건 사진도 잘 나왔고 사람도 멋져요.
B|Khéo nói ghê. Vậy để mình chụp lại cho bạn.|말을 참 잘하네요. 그럼 나도 찍어 줄게요.
A|Thôi, mình chụp hình xấu lắm.|아니에요, 나는 사진이 잘 안 나와요.
B|Vậy chụp chung một tấm đi, có mình đỡ cho.|그럼 같이 한 장 찍어요, 내가 옆에서 살려 줄게요.
A|Được. Mà gởi hình thì mình phải xin số bạn rồi.|좋아요. 그런데 사진을 보내려면 번호를 받아야겠네요.""",
'love_06': """B|Lên xe đi {a}. Đội nón bảo hiểm vô.|타요. 헬멧을 써요.
A|{A} chưa ngồi xe máy lần nào hết.|오토바이는 한 번도 안 타 봤어요.
B|Hổng sao, {b} chạy chậm thôi.|괜찮아요, 천천히 갈게요.
A|Tay {a} để đâu đây?|손은 어디에 둬요?
B|Vịn vai {b} cũng được, ôm eo cũng được.|어깨를 잡아도 되고 허리를 잡아도 돼요.
A|Vậy {a} vịn vai nha.|그럼 어깨를 잡을게요.
B|Rồi, đi nha!|자, 가요!
A|Á! Chậm chậm thôi {b} ơi!|아! 천천히요!
B|Mới hai chục cây số một giờ mà.|이제 시속 20킬로인데요.
A|Sao xe nào cũng chạy sát rạt vậy?|왜 오토바이가 다 이렇게 바짝 붙어서 가요?
B|Sài Gòn mà. Ủa, sao giờ {a} ôm eo rồi?|사이공이잖아요. 어, 왜 이제는 허리를 잡아요?
A|Tại… sợ quá. Đừng có cười!|그게… 너무 무서워서요. 웃지 마요!""",
'love_07': """A|Tối qua sao {b} hổng trả lời tin nhắn của {a}?|어젯밤에 왜 내 문자에 답을 안 했어요?
B|Xin lỗi {a}, {b} ngủ quên mất tiêu.|미안해요, 깜빡 잠들어 버렸어요.
A|{A} chờ tới mười hai giờ lận đó.|12시까지나 기다렸어요.
B|Thiệt hả? Tội {a} quá.|정말요? 미안해서 어떡해요.
A|Mà {a} thấy {b} còn đăng hình lúc mười một giờ.|그런데 11시에 사진을 올린 걸 봤는데요.
B|Ủa… {a} thấy hả?|어… 봤어요?
A|Thấy chứ. Hình tô phở bự chảng.|봤죠. 엄청 큰 쌀국수 사진을요.
B|Thôi được rồi, {b} nói thiệt nha.|알았어요, 솔직히 말할게요.
A|Ừ, nói đi.|네, 말해 봐요.
B|{B} viết đi viết lại hoài, mà hổng biết trả lời sao cho hay.|썼다 지웠다를 계속했는데, 어떻게 답해야 좋을지 모르겠더라고요.
A|Trời, vậy mà {a} tưởng {b} hổng thích {a}.|아이고, 나는 나를 안 좋아하는 줄 알았잖아요.
B|Thích mới khó trả lời đó.|좋아하니까 답하기가 어려운 거예요.""",
'love_08': """A|Nè, tui kể chuyện này, đừng nói ai nha.|있잖아, 내가 얘기를 하나 할 건데, 아무한테도 말하지 마.
B|Rồi, kể đi. Chuyện gì mà bí mật dữ vậy?|알았어, 말해 봐. 무슨 일인데 그렇게 비밀이야?
A|Tui thích một người rồi.|나 좋아하는 사람이 생겼어.
B|Thiệt hả? Ai vậy? Tui biết hông?|진짜? 누구야? 내가 아는 사람이야?
A|Biết. Người làm ở quán cà phê đầu hẻm đó.|알아. 골목 어귀 카페에서 일하는 사람이야.
B|À, hèn chi bữa nào bạn cũng uống ba ly cà phê.|아, 그래서 네가 맨날 커피를 세 잔씩 마셨구나.
A|Ừ, uống riết tối hổng ngủ được luôn.|응, 하도 마셔서 밤에 잠을 못 자.
B|Rồi nói chuyện với người ta chưa?|그래서 그 사람이랑 얘기는 해 봤어?
A|Rồi. Tui nói "cho một ly cà phê sữa đá".|해 봤지. "연유 커피 한 잔 주세요"라고 했어.
B|Trời đất, cái đó là gọi nước mà!|세상에, 그건 주문이잖아!
A|Thì từ từ. Mai tui tính nói thêm "ít ngọt".|천천히 하는 거지. 내일은 "덜 달게"도 말해 볼 거야.
B|Kiểu này chắc sang năm mới xin được số điện thoại.|이러다가는 내년에나 번호를 받겠다.""",
'love_09': """B|Hôm qua {a} đi với ai ở chợ đêm vậy?|어제 야시장에 누구랑 갔어요?
A|Ủa, {b} thấy {a} hả?|어, 나를 봤어요?
B|Thấy. Hai người cười nói vui lắm mà.|봤어요. 둘이 아주 즐겁게 웃고 떠들던데요.
A|À, người đó là chủ nhà trọ của {a}.|아, 그 사람은 우리 숙소 주인이에요.
B|Chủ nhà trọ mà đi chợ đêm chung hả?|숙소 주인이랑 야시장을 같이 가요?
A|Tại {a} nhờ chỉ chỗ mua đồ.|물건 살 곳을 알려 달라고 부탁했거든요.
B|Mua gì mà phải đi buổi tối?|뭘 사는데 밤에 가야 해요?
A|Mua cái này nè. Tặng {b} đó.|이걸 샀어요. 그쪽한테 주려고요.
B|Hả? Cho {b} hả?|네? 나한테요?
A|Ừ. {A} tính để mai mới đưa, cho bất ngờ.|네. 깜짝 놀라게 내일 주려고 했는데요.
B|Trời ơi… {b} xin lỗi. {B} ghen bậy rồi.|아이고… 미안해요. 괜히 질투했네요.
A|Hổng sao. Biết {b} ghen, {a} còn thấy vui nữa.|괜찮아요. 질투했다니까 오히려 기분이 좋은데요.""",
'love_10': """B|Mai {a} bay rồi hả?|내일 비행기를 타요?
A|Ừ, tám giờ sáng.|네, 아침 8시요.
B|Lẹ ghê. Mới đó mà hết một tháng rồi.|진짜 빠르네요. 어느새 한 달이 다 갔어요.
A|{A} cũng hổng muốn đi chút nào.|나도 정말 가기 싫어요.
B|Vậy thì ở lại đi.|그럼 가지 마요.
A|Ở lại rồi ai nuôi {a}?|여기 남으면 누가 나를 먹여 살려요?
B|{B} nuôi. Ngày ba bữa cơm tấm.|내가요. 하루 세 끼를 껌땀으로요.
A|Nghe hấp dẫn dữ ha.|그거 꽤 끌리는데요.
B|Giỡn thôi. Mà nhớ nhắn tin cho {b} nha.|농담이에요. 그런데 문자는 꼭 해요.
A|Nhớ chứ. Ngày nào {a} cũng nhắn.|당연하죠. 매일 할게요.
B|Nói thì hay lắm. Rồi chừng nào {a} quay lại?|말은 잘해요. 그래서 언제 다시 와요?
A|{A} đặt vé rồi. Ba tháng nữa gặp lại nha.|벌써 표를 끊었어요. 석 달 뒤에 다시 만나요.""",
}
