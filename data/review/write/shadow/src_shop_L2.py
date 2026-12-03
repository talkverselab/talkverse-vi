"""새 프롬프트 형식 L2 회화 — 주제 「쇼핑·맛집」 10편. Claude 가 쓴 밑글(2026-12-03). 절벽 L1·L2 에서 아직 안 나온 낱말을 넣음.
가게 주인·점원과는 cô–con, chị–em, 친구끼리는 tui·bạn. {anh} = 남자판 anh · 여자판 chị."""
EP = {
'shop_01': ['bao nhiêu', 'mắc quá', 'bớt chút đi', 'mua mở hàng', 'lỗ vốn'],
'shop_02': ['đổi', 'chật', 'thử', 'vừa khít', 'thật ra'],
'shop_03': ['người thân', 'tất cả', 'làm quà', 'ăn thử', 'gói lại'],
'shop_04': ['cho con', 'ít cay', 'ăn liền', 'ngon bá cháy', 'thêm một phần'],
'shop_05': ['xếp hàng', 'chờ lâu', 'đáng', 'hết bánh mì', 'tới lượt'],
'shop_06': ['kêu lộn', 'hổng phải', 'đổi lại', 'uống luôn', 'có lẽ'],
'shop_07': ['đặt đồ ăn', 'phí giao', 'tới chưa', 'lạc đường', 'nguội'],
'shop_08': ['tính tiền', 'có bịch hông', 'tiền thối', 'quẹt thẻ', 'khỏi'],
'shop_09': ['ăn thử', 'ngọt lịm', 'một ký', 'lựa giùm', 'chín'],
'shop_10': ['chia tiền', 'ai kêu gì', 'mời', 'lần sau', 'huề'],
}
T = {
'shop_01': """A|Cô ơi, cái áo này bao nhiêu vậy cô?|아주머니, 이 옷은 얼마예요?
B|Ba trăm ngàn con.|30만 동이야.
A|Mắc quá cô ơi. Bớt chút đi cô.|너무 비싸요. 좀 깎아 주세요.
B|Hàng đẹp mà con. Thôi, hai trăm tám.|물건이 좋잖아. 그래, 28만.
A|Một trăm rưỡi nha cô.|15만으로 해 주세요.
B|Trời, trả vậy cô lỗ vốn sao.|아이고, 그렇게 부르면 내가 밑지잖아.
A|Con là sinh viên mà cô.|저는 학생이잖아요.
B|Sinh viên gì mà trả giá giỏi dữ vậy. Hai trăm.|무슨 학생이 값을 그렇게 잘 깎아. 20만.
A|Dạ thôi, con đi coi chỗ khác.|아니에요, 다른 데를 볼게요.
B|Khoan, khoan! Mua mở hàng cho cô, một trăm bảy.|잠깐, 잠깐! 오늘 첫 손님이니까 17만.
A|Dạ, vậy con lấy. Cô cười lên đi cô.|네, 그럼 살게요. 웃으세요.
B|Cười gì nổi. Ai dạy con trả giá vậy? Mai dắt người đó tới đây cho cô coi mặt.|웃음이 나오겠어? 누가 값 깎는 걸 가르쳤어? 내일 그 사람을 데려와 봐, 얼굴 좀 보게.""",
'shop_02': """A|Chị ơi, em muốn đổi cái quần này.|저기요, 이 바지를 바꾸고 싶어요.
B|Dạ, có chuyện gì vậy {anh}?|네, 무슨 문제가 있으세요?
A|Hơi chật. Hôm qua thử thì vừa mà.|좀 작아요. 어제 입어 봤을 때는 맞았는데요.
B|Dạ, hôm qua {anh} thử lúc mấy giờ?|네, 어제 몇 시에 입어 보셨어요?
A|Buổi sáng, trước khi ăn.|아침에, 밥 먹기 전에요.
B|Còn bữa nay?|오늘은요?
A|Thật ra… em mới ăn hai tô phở.|사실… 방금 쌀국수를 두 그릇 먹었어요.
B|Dạ, vậy là cái quần hổng có lỗi rồi.|네, 그럼 바지 잘못은 아니네요.
A|Chị nói đúng. Mà em vẫn muốn đổi số lớn hơn.|맞는 말씀이에요. 그래도 큰 치수로 바꾸고 싶어요.
B|Dạ được. {Anh} thử cái này coi.|네, 됩니다. 이걸 입어 보세요.
A|Vừa khít luôn. Lấy cái này.|딱 맞네요. 이걸로 할게요.
B|Dạ. Mà lần sau {anh} nhớ đi mua đồ sau khi ăn nha.|네. 그리고 다음에는 꼭 식사하신 뒤에 옷을 사러 오세요.""",
'shop_03': """B|Con kiếm gì đó con?|뭘 찾아?
A|Dạ, con muốn mua quà cho người thân ở nhà.|네, 집에 있는 가족한테 줄 선물을 사려고요.
B|Mua cho mấy người?|몇 명한테 줄 건데?
A|Dạ, tất cả là tám người.|네, 전부 여덟 명이요.
B|Nhiều dữ. Vậy lấy cà phê hay bánh dừa?|많네. 그럼 커피로 할래, 코코넛 과자로 할래?
A|Cái nào làm quà thì tốt hơn cô?|선물로는 어느 쪽이 더 좋아요?
B|Cà phê thì thơm, bánh dừa thì ai cũng ăn được.|커피는 향이 좋고, 코코넛 과자는 누구나 먹을 수 있지.
A|Vậy con lấy tám bịch bánh dừa.|그럼 코코넛 과자 여덟 봉지를 주세요.
B|Con ăn thử chưa? Thử một miếng đi.|먹어 봤어? 한 조각 먹어 봐.
A|Dạ… ngon quá. Cô cho con mười bịch đi.|네… 정말 맛있네요. 열 봉지 주세요.
B|Ủa, tám người mà?|어, 여덟 명이라며?
A|Dạ, hai bịch con ăn trên máy bay. Cô gói lại giùm con nha.|네, 두 봉지는 제가 비행기에서 먹으려고요. 싸 주세요.""",
'shop_04': """A|Cô ơi, cho con một phần bánh tráng trộn.|아주머니, 반짱쫀 하나 주세요.
B|Ăn cay được hông con?|매운 건 먹을 수 있어?
A|Dạ, ít cay thôi cô.|네, 조금만 맵게 해 주세요.
B|Rồi. Ăn liền hay đem về?|그래. 바로 먹어, 가져가?
A|Dạ ăn liền. Con đói lắm rồi.|바로 먹을게요. 배가 많이 고파요.
B|Nè con. Ăn đi cho nóng… à, cho ngon.|자. 따뜻할 때… 아니, 맛있을 때 먹어.
A|Dạ. Trời ơi, ngon bá cháy luôn cô!|네. 와, 정말 끝내주게 맛있어요!
B|Ai dạy con nói "bá cháy" vậy?|"끝내준다"는 말은 누가 가르쳐 줬어?
A|Dạ, mấy bạn ở nhà trọ. Con nói đúng hông cô?|숙소 친구들이요. 제가 맞게 말했어요?
B|Đúng, mà nghe mắc cười quá.|맞아, 근데 듣기에 너무 웃겨.
A|Vậy cho con thêm một phần nữa, cay hơn chút.|그럼 하나 더 주세요, 조금 더 맵게요.
B|Rồi. Phần này cô làm "bá cháy" hơn cho con.|그래. 이번에는 더 "끝내주게" 만들어 줄게.""",
'shop_05': """A|Bạn ơi, mọi người xếp hàng mua gì vậy?|저기요, 다들 뭘 사려고 줄을 서 있어요?
B|Bánh mì đó. Quán này nổi tiếng lắm.|반미요. 이 가게가 아주 유명해요.
A|Chờ lâu hông bạn?|오래 기다려요?
B|Chừng nửa tiếng.|한 30분요.
A|Nửa tiếng cho một ổ bánh mì hả? Có đáng hông?|반미 하나에 30분요? 그럴 만해요?
B|Đáng chứ. Tui tuần nào cũng tới.|그럼요. 나는 매주 와요.
A|Vậy tui đứng sau bạn nha.|그럼 뒤에 설게요.
B|Ừ. Mà bạn nhớ kêu loại đặc biệt, thêm pa-tê.|네. 그리고 꼭 특 반미로, 파테 추가로 시켜요.
A|Rồi. Ủa, sao người ta đi về hết vậy?|알았어요. 어, 왜 사람들이 다 돌아가요?
B|Chết rồi, hết bánh mì rồi!|아이고, 반미가 다 떨어졌대요!
A|Hả? Mình mới chờ hai chục phút mà.|네? 우리 이제 20분 기다렸는데요.
B|Thôi, mai tới sớm hơn. Tui giữ chỗ cho bạn, tới lượt mình là đầu tiên.|됐어요, 내일 더 일찍 와요. 내가 자리를 맡아 줄게요, 우리가 첫 번째로요.""",
'shop_06': """A|Em ơi, ly này hổng phải của {anh}.|저기요, 이건 제 것이 아닌데요.
B|Dạ? {Anh} kêu trà đào mà?|네? 복숭아차를 시키셨잖아요?
A|Hông, {anh} kêu cà phê sữa.|아니요, 연유 커피를 시켰어요.
B|Dạ chết, em kêu lộn rồi. Em xin lỗi.|아이고, 제가 주문을 잘못 넣었네요. 죄송합니다.
A|Hổng sao. Em đổi lại giùm {anh} nha.|괜찮아요. 바꿔 주세요.
B|Dạ. Mà ly trà đào này {anh} uống luôn đi, em mời.|네. 그런데 이 복숭아차는 그냥 드세요, 제가 드리는 거예요.
A|Thiệt hả? Vậy cảm ơn em.|정말요? 그럼 고마워요.
B|Dạ, cà phê của {anh} đây.|네, 커피 나왔습니다.
A|Ủa, ly này là cà phê đen mà em.|어, 이건 블랙커피인데요.
B|Trời ơi, em lại lộn nữa rồi.|아이고, 제가 또 틀렸네요.
A|Thôi, có lẽ bữa nay {anh} uống ba ly luôn.|됐어요, 오늘은 세 잔을 다 마셔야 할 것 같네요.
B|Dạ, ly thứ ba em hứa là đúng. Còn hổng đúng nữa thì em mời luôn bánh.|네, 세 번째 잔은 꼭 맞게 드릴게요. 또 틀리면 케이크도 드릴게요.""",
'shop_07': """B|Đói quá. Mình đặt đồ ăn đi.|배고파. 우리 배달시키자.
A|Đặt gì?|뭘 시켜?
B|Cơm gà. Quán này phí giao có mười ngàn.|치킨 라이스. 이 가게는 배달비가 만 동밖에 안 해.
A|Được. Đặt hai phần nha.|좋아. 두 개 시켜.
B|Rồi. Ba chục phút nữa tới.|됐어. 30분 뒤에 온대.
A|Một tiếng rồi đó. Tới chưa?|벌써 한 시간이야. 아직이야?
B|Để tui coi… Ủa, anh giao hàng đang chạy ra hướng sân bay.|어디 보자… 어, 배달 기사님이 공항 쪽으로 가고 있어.
A|Sân bay? Nhà mình đâu có gần sân bay.|공항? 우리 집은 공항 근처가 아니잖아.
B|Chắc ảnh lạc đường rồi. Để tui gọi.|길을 잃으셨나 봐. 전화해 볼게.
A|Ảnh nói sao?|뭐라고 하셔?
B|Ảnh nói xin lỗi, ảnh mới làm bữa đầu. Mười phút nữa tới.|죄송하대, 오늘이 일 시작한 첫날이래. 10분 뒤에 온대.
A|Thôi kệ. Cơm nguội cũng được, miễn là cơm tới.|됐어. 식은 밥도 괜찮아, 오기만 하면 돼.""",
'shop_08': """A|Em ơi, tính tiền giùm {anh}.|저기요, 계산해 주세요.
B|Dạ, của {anh} hết bốn mươi lăm ngàn.|네, 전부 4만 5천 동입니다.
A|{Anh} quẹt thẻ được hông?|카드로 돼요?
B|Dạ được. {Anh} có lấy bịch hông?|네, 됩니다. 봉투 드릴까요?
A|Khỏi em, {anh} có túi rồi.|괜찮아요, 가방이 있어요.
B|Dạ. Ủa, thẻ này hổng quẹt được {anh} ơi.|네. 어, 이 카드는 결제가 안 되는데요.
A|Vậy hả? Vậy {anh} trả tiền mặt.|그래요? 그럼 현금으로 낼게요.
B|Dạ. {Anh} đưa năm trăm ngàn hả? Em hổng đủ tiền thối.|네. 50만 동짜리를 주시는 거예요? 거스름돈이 모자라요.
A|{Anh} hổng có tiền nhỏ hơn.|더 작은 돈이 없어요.
B|Dạ, vậy {anh} mua thêm gì đi cho đủ.|네, 그럼 뭘 더 사서 맞춰 주세요.
A|Thêm bao nhiêu thì đủ?|얼마나 더 사면 돼요?
B|Dạ, chừng bốn trăm ngàn nữa.|네, 한 40만 동어치요.""",
'shop_09': """B|Xoài nè con, ngọt lắm, ăn thử đi.|망고야, 아주 달아, 먹어 봐.
A|Dạ. Ngọt lịm luôn cô. Bao nhiêu một ký vậy cô?|네. 정말 꿀맛이네요. 1킬로에 얼마예요?
B|Sáu chục ngàn một ký.|1킬로에 6만 동.
A|Dạ, cho con một ký. Cô lựa giùm con trái chín nha.|네, 1킬로 주세요. 익은 걸로 골라 주세요.
B|Rồi. Ăn thử chôm chôm luôn nè.|그래. 람부탄도 먹어 봐.
A|Dạ, cũng ngon. Mà con mua xoài thôi cô.|네, 이것도 맛있네요. 그런데 망고만 살게요.
B|Thử măng cụt nữa. Mùa này ngon nhứt.|망고스틴도 먹어 봐. 지금이 제일 맛있는 철이야.
A|Dạ ngon. Mà cô ơi, con ăn thử nhiều quá, con ngại.|맛있어요. 그런데 너무 많이 먹어 봐서 죄송해요.
B|Ngại gì, ăn đi. Sầu riêng nè, dám thử hông?|죄송하긴, 먹어. 두리안인데, 먹어 볼 용기 있어?
A|Dạ… để con thử. Ủa, thơm mà!|네… 먹어 볼게요. 어, 향이 좋은데요!
B|Thấy chưa. Vậy lấy mỗi thứ một ký nha?|거봐. 그럼 한 가지씩 1킬로 줄까?
A|Dạ thôi, con no rồi. Con ăn thử mà no thiệt đó cô.|아니에요, 배불러요. 맛만 봤는데 진짜로 배가 불러요.""",
'shop_10': """A|Ăn xong rồi. Giờ chia tiền sao đây?|다 먹었다. 이제 돈은 어떻게 나눠?
B|Chia đôi cho lẹ.|빨리 반으로 나누자.
A|Khoan. Bạn kêu ba món, tui kêu có một.|잠깐. 너는 세 가지를 시켰고 나는 하나만 시켰어.
B|Mà bạn ăn món của tui nữa mà.|근데 너는 내 것도 먹었잖아.
A|Tui ăn thử có một miếng.|한 입 맛만 봤지.
B|Một miếng mà hết nửa dĩa.|한 입에 접시 절반이 없어졌는데.
A|Thôi được, vậy ai kêu gì thì trả cái đó.|알았어, 그럼 각자 시킨 것만 내자.
B|Vậy ly nước bạn uống của tui tính sao?|그럼 네가 마신 내 음료수는 어떻게 계산해?
A|Trời, tính kỹ dữ vậy.|아이고, 계산을 참 꼼꼼하게도 한다.
B|Giỡn thôi. Bữa nay tui mời.|농담이야. 오늘은 내가 살게.
A|Thiệt hả? Vậy lần sau tui mời lại, coi như huề.|진짜? 그럼 다음에는 내가 살게, 그걸로 퉁치자.
B|Được. Mà lần sau mình đi ăn chỗ mắc hơn nha.|좋아. 근데 다음에는 더 비싼 데로 가자.""",
}
