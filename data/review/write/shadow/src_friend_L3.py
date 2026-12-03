"""새 프롬프트 형식 L3 회화 — 주제 「친구」 7편. Claude 가 쓴 밑글(2026-12-03). 친구끼리는 tui·bạn, 남녀 같음. 한 줄 두세 문장까지, 16줄."""
EP = {
'friend_01': ['kế hoạch', 'tranh thủ', 'hợp lý', 'biết đâu', 'coi chừng', 'tùy bạn', 'khắp nơi', 'công nhận'],
'friend_02': ['thoải mái', 'đừng ngại', 'xung quanh', 'trang trí', 'cha mẹ', 'ngày xưa', 'bạn bè', 'hỏi thăm'],
'friend_03': ['tổ chức', 'nói dối', 'phát hiện', 'giải thích', 'nghi ngờ', 'sự thật', 'xuất hiện', 'hoàn toàn'],
'friend_05': ['tâm sự', 'áp lực', 'ước mơ', 'chấp nhận', 'thông cảm', 'tinh thần', 'hiện tại', 'tin tưởng'],
'friend_07': ['hình ảnh', 'ánh sáng', 'tưởng tượng', 'lâu lâu', 'quá khứ', 'tính cách', 'để ý', 'câu chuyện'],
'friend_08': ['thông báo', 'kết thúc', 'giải quyết', 'di chuyển', 'chờ đợi', 'vì thế', 'tùy', 'dễ dàng'],
'friend_10': ['thề', 'tệ', 'tức', 'xứng đáng', 'phạt', 'làm ơn', 'tào lao', 'chính xác'],
}
T = {
'friend_01': """B|Tháng sau tui được nghỉ ba ngày. Mình lên kế hoạch đi đâu đó đi.|다음 달에 사흘을 쉬어. 우리 어디 갈지 계획을 세우자.
A|Ba ngày thì tranh thủ đi Đà Lạt được đó. Tui nghe nói trên đó mát lắm.|사흘이면 짬을 내서 달랏에 갈 수 있어. 거기는 엄청 시원하다고 들었어.
B|Hợp lý. Mà đi xe khách hay bay? Bay thì lẹ nhưng mắc hơn.|괜찮네. 그런데 버스로 갈까, 비행기로 갈까? 비행기는 빠르지만 더 비싸.
A|Đi xe khách ban đêm đi. Ngủ một giấc là tới, khỏi tốn tiền khách sạn một đêm.|밤 버스로 가자. 한숨 자면 도착하니까 하룻밤 숙박비도 아낄 수 있어.
B|Công nhận bạn tính giỏi ghê. Vậy trên đó mình ở đâu?|너 계산 잘한다는 건 인정해. 그럼 거기서는 어디서 자?
A|Tui thấy có mấy chỗ homestay nhỏ nhỏ, nhìn ra đồi thông. Giá cũng mềm.|작은 홈스테이가 몇 군데 있더라. 소나무 언덕이 보이고 값도 싸.
B|Nghe thích quá. Mà coi chừng mùa này hay mưa đó nha.|듣기만 해도 좋다. 그런데 이맘때는 비가 자주 오니까 조심해야 해.
A|Mưa thì mình ngồi quán cà phê, biết đâu lại vui hơn đi khắp nơi.|비가 오면 카페에 앉아 있지 뭐. 여기저기 돌아다니는 것보다 더 재미있을지도 몰라.
B|Bạn lúc nào cũng nghĩ ra được cách hết. Vậy ai đặt vé?|너는 언제나 방법을 생각해 내는구나. 그럼 표는 누가 예매해?
A|Tùy bạn. Bạn đặt vé thì tui đặt phòng, chia ra cho đều.|네 마음대로 해. 네가 표를 예매하면 내가 방을 예약할게. 공평하게 나누자.
B|Được. Mà tui nói trước, tui hay ngủ quên lắm, bạn phải gọi tui đó.|좋아. 그런데 미리 말해 두는데, 나는 자주 늦잠을 자니까 네가 깨워 줘야 해.
A|Xe chạy mười giờ đêm mà bạn cũng ngủ quên được hả?|버스가 밤 10시에 출발하는데도 늦잠을 잘 수 있어?
B|Được chứ. Lần trước tui ngủ trưa, dậy thì trời tối thui luôn.|그럼. 지난번에는 낮잠을 잤는데 일어나 보니 완전히 깜깜했어.
A|Trời đất. Vậy bữa đó tui qua nhà bạn trước một tiếng cho chắc.|세상에. 그럼 그날은 확실하게 하려고 내가 한 시간 일찍 너희 집에 갈게.
B|Vậy thì tốt quá. Tiện thể xách ba lô giùm tui luôn nha.|그러면 정말 좋지. 가는 김에 내 배낭도 좀 들어 줘.
A|Thôi đi, tui là bạn của bạn chứ đâu phải người xách đồ!|됐거든, 나는 네 친구지 짐꾼이 아니야!""",
'friend_02': """B|Vô nhà đi bạn, cứ thoải mái nha. Nhà tui đông người nên hơi ồn.|들어와, 편하게 있어. 우리 집은 식구가 많아서 좀 시끄러워.
A|Có sao đâu, đông mới vui. Ủa, nhà bạn trang trí đẹp quá vậy?|괜찮아, 많아야 재미있지. 어, 집을 왜 이렇게 예쁘게 꾸몄어?
B|Tại tuần sau là đám giỗ ông nội, cả nhà dọn dẹp từ hôm qua tới giờ.|다음 주가 할아버지 제사라서 온 식구가 어제부터 지금까지 치우고 있어.
A|Vậy hả? Tui tới lúc này có phiền mọi người hông?|그래? 내가 이럴 때 와서 다들 번거롭지 않을까?
B|Đừng ngại. Cha mẹ tui thích có khách lắm, nãy giờ cứ hỏi thăm bạn hoài.|부담 갖지 마. 우리 부모님은 손님 오는 걸 정말 좋아하셔서 아까부터 계속 네 안부를 물으셨어.
A|Thiệt hả? Vậy tui phải chào cho đàng hoàng mới được.|정말? 그럼 제대로 인사를 드려야겠네.
B|Ba ơi, bạn con tới rồi nè. Bạn ngồi đây đi, ba tui hay kể chuyện ngày xưa lắm.|아빠, 내 친구 왔어요. 여기 앉아, 우리 아빠는 옛날이야기를 자주 하셔.
A|Tui thích nghe lắm. Mà tui nghe chưa giỏi, chắc phải nhờ bạn giải thích thêm.|나는 듣는 걸 좋아해. 그런데 아직 잘 못 알아들어서 네가 더 설명해 줘야 할 것 같아.
B|Yên tâm. Ba tui nói chậm lắm, một câu chuyện mà kể cả tiếng đồng hồ.|걱정 마. 우리 아빠는 말이 아주 느려서 이야기 하나를 한 시간 내내 하셔.
A|Ha ha. Mà xung quanh nhà bạn nhiều cây ghê, mát thiệt.|하하. 그런데 너희 집 둘레에는 나무가 정말 많다. 진짜 시원해.
B|Ông nội tui trồng hết đó. Cây xoài kia còn lớn tuổi hơn tui nữa.|우리 할아버지가 다 심으셨어. 저 망고나무는 나보다 나이가 많아.
A|Vậy chắc trái nhiều lắm ha?|그럼 열매도 많이 열리겠네?
B|Nhiều lắm, ăn hổng hết nên bạn bè tới chơi là má tui bắt xách về.|엄청 많아. 다 못 먹으니까 친구들이 놀러 오면 엄마가 싸 들고 가게 하셔.
A|Vậy bữa nay tui cũng được xách về hả?|그럼 오늘은 나도 들고 가는 거야?
B|Chắc chắn rồi. Má tui để sẵn một bịch ngoài cửa kìa.|당연하지. 엄마가 벌써 한 봉지를 문 앞에 내놓으셨어.
A|Trời, tui chưa kịp chào mà đã có quà rồi!|세상에, 인사도 드리기 전에 벌써 선물이 생겼네!""",
'friend_03': """B|Nè, thứ bảy này mình tổ chức sinh nhật bất ngờ cho Lan nha.|있잖아, 이번 토요일에 란한테 깜짝 생일 파티를 열어 주자.
A|Hay đó. Nhưng Lan tinh lắm, chỉ cần mình lỡ miệng là phát hiện liền.|좋은 생각이야. 그런데 란은 눈치가 빨라서 우리가 말실수만 해도 바로 알아챌 거야.
B|Bởi vậy tui mới cần bạn. Bạn rủ Lan đi cà phê, tui ở nhà chuẩn bị.|그래서 네가 필요한 거야. 네가 란을 카페에 데려가면 나는 집에서 준비할게.
A|Vậy là tui phải nói dối hả? Tui nói dối dở lắm, mặt tui đỏ liền.|그럼 내가 거짓말을 해야 하는 거야? 나는 거짓말을 정말 못해. 얼굴이 금방 빨개져.
B|Đâu phải nói dối, chỉ là chưa nói sự thật thôi.|거짓말이 아니라 아직 사실을 말하지 않는 것뿐이야.
A|Nghe cũng có lý. Mà nếu Lan hỏi sao tự nhiên rủ đi cà phê thì sao?|듣고 보니 그럴듯하네. 그런데 란이 왜 갑자기 카페에 가자고 하느냐고 물으면 어떡해?
B|Thì bạn giải thích là bạn muốn tập nói tiếng Việt. Hoàn toàn hợp lý mà.|그러면 베트남어 말하기를 연습하고 싶다고 설명해. 완전히 말이 되잖아.
A|Ừ ha. Vậy mấy giờ tui dẫn Lan về?|그렇네. 그럼 몇 시에 란을 데리고 돌아와?
B|Sáu giờ. Đừng về sớm nha, tui thổi bong bóng chậm lắm.|6시. 일찍 오지 마, 나는 풍선을 아주 느리게 불거든.
A|Còn bánh kem thì ai mua?|케이크는 누가 사?
B|Tui đặt rồi. Chỉ sợ Lan nghi ngờ rồi tự nhiên xuất hiện ở nhà thôi.|내가 주문했어. 란이 의심해서 갑자기 집에 나타날까 봐 그게 걱정이야.
A|Vậy tui sẽ kêu thêm một ly nữa để giữ Lan lại.|그럼 내가 한 잔을 더 시켜서 란을 붙잡아 둘게.
B|Giỏi. Mà khoan, hôm qua bạn có nói gì với Lan chưa?|잘한다. 그런데 잠깐, 어제 란한테 무슨 말을 하지는 않았지?
A|Chưa… Tui chỉ hỏi Lan thích bánh vị gì thôi.|안 했어… 란한테 무슨 맛 케이크를 좋아하느냐고만 물어봤어.
B|Trời ơi! Vậy là lộ hết trơn rồi còn gì!|아이고! 그럼 다 들킨 거잖아!
A|Hèn chi Lan cười hoài rồi nói «thứ bảy gặp nha»…|어쩐지 란이 계속 웃으면서 «토요일에 봐»라고 하더라…""",
'friend_05': """B|Dạo này tui ngủ hổng được, cứ nằm xuống là nghĩ đủ thứ chuyện.|요즘 잠을 못 자. 눕기만 하면 온갖 생각이 들어.
A|Có chuyện gì vậy? Muốn tâm sự thì tui nghe nè.|무슨 일이야? 털어놓고 싶으면 내가 들을게.
B|Ba má muốn tui về quê làm, mà tui lại muốn ở lại Sài Gòn. Áp lực ghê.|부모님은 내가 고향에 내려와서 일하기를 바라시는데 나는 사이공에 남고 싶어. 부담이 정말 커.
A|Khó thiệt. Mà bạn ở lại đây để làm gì?|정말 어렵네. 그런데 너는 여기 남아서 뭘 하려고?
B|Tui có ước mơ mở một quán cà phê nhỏ. Nói ra sợ ba má cười.|작은 카페를 여는 게 꿈이야. 말하면 부모님이 웃으실까 봐 겁나.
A|Sao lại cười? Ước mơ đó đàng hoàng mà. Bạn nói với ba má chưa?|왜 웃으셔? 그건 번듯한 꿈인데. 부모님께 말씀드렸어?
B|Chưa dám. Tui sợ ba má hổng chấp nhận.|아직 엄두가 안 나. 부모님이 받아들이지 않으실까 봐 무서워.
A|Tui nghĩ ba má bạn chỉ lo cho bạn thôi. Bạn giải thích kỹ thì chắc ba má thông cảm.|내 생각에 부모님은 너를 걱정하시는 것뿐이야. 자세히 설명하면 아마 이해해 주실 거야.
B|Bạn nghĩ vậy thiệt hả? Hiện tại tui chưa có nhiều tiền, nói ra nghe như tào lao.|정말 그렇게 생각해? 지금은 돈도 많지 않아서 말하면 헛소리처럼 들릴 것 같아.
A|Thì bạn viết kế hoạch ra giấy. Có con số thì người lớn dễ tin tưởng hơn.|그럼 계획을 종이에 적어 봐. 숫자가 있으면 어른들이 더 쉽게 믿어 주셔.
B|Ừ ha, tui chưa nghĩ tới chuyện đó.|아 그렇네, 그건 생각을 못 했어.
A|Tối nay tui rảnh, mình ngồi viết chung. Hai cái đầu vẫn hơn một.|오늘 저녁에 나는 한가하니까 같이 앉아서 쓰자. 머리 두 개가 하나보다 낫잖아.
B|Cảm ơn bạn nha. Nói ra được, tinh thần tui nhẹ hẳn.|고마워. 털어놓고 나니까 마음이 훨씬 가벼워졌어.
A|Có gì đâu. Mà sau này quán mở rồi, tui được uống miễn phí chứ?|별말을. 그런데 나중에 가게를 열면 나는 공짜로 마실 수 있는 거지?
B|Ly đầu tiên thôi. Từ ly thứ hai là tính tiền gấp đôi.|첫 잔만이야. 두 번째 잔부터는 값을 두 배로 받을 거야.
A|Chưa mở quán mà đã biết buôn bán rồi, vậy là tui yên tâm!|가게를 열기도 전에 벌써 장사할 줄 아네. 그럼 나는 안심이다!""",
'friend_07': """B|Coi nè, hình hồi tụi mình đi biển tháng trước. Tui mới rửa ra đó.|이것 봐, 지난달에 우리가 바다에 갔을 때 사진이야. 방금 뽑아 왔어.
A|Trời, thời này mà bạn còn rửa hình ra giấy hả?|세상에, 요즘 같은 때에 아직도 사진을 종이로 뽑아?
B|Tại hình ảnh trong điện thoại lâu lâu mới mở ra coi. Cầm trên tay thấy khác lắm.|휴대폰 속 사진은 어쩌다 한 번 열어 보니까. 손에 들고 보면 느낌이 아주 달라.
A|Công nhận. Tấm này ánh sáng đẹp ghê, nhìn như trong phim.|인정해. 이 사진은 빛이 정말 예쁘다. 영화 속 같아.
B|Tấm đó chụp lúc mặt trời lặn đó. Còn tấm này thì bạn nhắm mắt.|그건 해가 질 때 찍은 거야. 그리고 이 사진에서는 네가 눈을 감았어.
A|Xóa giùm tui đi! À quên, hình giấy thì xóa sao được.|그것 좀 지워 줘! 아 참, 종이 사진은 지울 수가 없지.
B|Bởi vậy tui mới rửa ra đó. Tấm này tui sẽ dán lên tường.|그래서 뽑은 거야. 이 사진은 벽에 붙일 거야.
A|Bạn ác quá. Mà tấm kia ai chụp vậy? Có cả hai đứa mình luôn.|너 너무 못됐다. 그런데 저 사진은 누가 찍었어? 우리 둘이 다 나왔네.
B|Một chú bán nước dừa chụp giùm. Chú đó để ý thấy tụi mình loay hoay hoài.|코코넛 주스를 파는 아저씨가 찍어 주셨어. 우리가 계속 쩔쩔매는 걸 눈여겨보셨대.
A|À, tui nhớ rồi. Chú còn kể câu chuyện hồi trẻ chú đi biển nữa.|아, 기억난다. 아저씨가 젊을 때 배를 타던 이야기도 해 주셨지.
B|Ừ. Nghe chú kể mà tui tưởng tượng ra cả một bộ phim.|응. 아저씨 이야기를 듣는데 영화 한 편이 통째로 떠오르더라.
A|Tính cách của chú vui ghê. Lần sau mình ghé lại thăm chú nha.|아저씨 성격이 정말 유쾌하셔. 다음에 또 들러서 뵙자.
B|Được. Mà nhìn hình mới thấy, một tháng thôi mà bạn đen hơn nhiều.|좋아. 그런데 사진을 보니까 알겠다. 한 달 만에 네가 훨씬 탔네.
A|Thì quá khứ trắng, hiện tại đen, có sao đâu.|과거에는 하얬고 지금은 까맣고, 그게 뭐 어때.
B|Vậy tấm nhắm mắt này tui ghi là «quá khứ đáng nhớ» nha.|그럼 눈 감은 이 사진에는 «기억할 만한 과거»라고 적을게.
A|Ghi vậy thì tui cũng dán một tấm xấu của bạn lên tường nhà tui!|그렇게 적으면 나도 네 못 나온 사진을 우리 집 벽에 붙일 거야!""",
'friend_08': """B|Alo, bạn coi tin nhắn chưa? Người ta mới thông báo là chiều nay mưa lớn.|여보세요, 문자 봤어? 방금 오늘 오후에 큰비가 온다고 알림이 왔어.
A|Coi rồi. Vậy buổi đi chơi ngoài trời của mình kết thúc trước khi bắt đầu hả?|봤어. 그럼 우리 야외 나들이는 시작하기도 전에 끝난 거야?
B|Chưa đâu. Mình giải quyết được mà, chỉ cần đổi chỗ thôi.|아직 아니야. 우리가 해결할 수 있어, 장소만 바꾸면 돼.
A|Đổi đi đâu? Trời mưa thì di chuyển cũng khó.|어디로 바꿔? 비가 오면 이동하기도 힘들어.
B|Gần nhà bạn có trung tâm thương mại mà. Trong đó có chỗ chơi, có chỗ ăn.|너희 집 근처에 쇼핑몰이 있잖아. 그 안에 놀 데도 있고 먹을 데도 있어.
A|Ừ ha. Vì thế mà cuối tuần chỗ đó lúc nào cũng đông.|그렇네. 그래서 주말이면 거기가 늘 붐비는구나.
B|Đông cũng được, còn hơn ngồi nhà chờ đợi trời tạnh.|붐벼도 괜찮아. 집에 앉아서 비가 그치기를 기다리는 것보다는 나아.
A|Vậy mấy giờ gặp? Bạn đi bằng gì tới?|그럼 몇 시에 만나? 너는 뭘 타고 와?
B|Tui kêu xe hơi. Mưa mà chạy xe máy là ướt như chuột.|나는 차를 부를 거야. 비 오는데 오토바이를 타면 생쥐처럼 흠뻑 젖어.
A|Tui đi bộ qua cũng được, có năm phút à.|나는 걸어서 가도 돼. 5분밖에 안 걸려.
B|Sướng ghê. Vậy tới nơi rồi mình làm gì trước?|좋겠다. 그럼 도착하면 뭘 먼저 할까?
A|Tùy bạn. Coi phim cũng được, chơi trò chơi cũng được.|너 좋을 대로 해. 영화를 봐도 되고 게임을 해도 돼.
B|Vậy coi phim trước, ăn sau. Tui đặt vé trên điện thoại cho dễ dàng.|그럼 영화를 먼저 보고 밥은 나중에 먹자. 쉽게 휴대폰으로 표를 예매할게.
A|Được. Mà nhớ chọn phim vui vui nha, trời mưa coi phim buồn là tui khóc đó.|좋아. 그런데 꼭 재미있는 영화로 골라. 비 오는 날 슬픈 영화를 보면 나는 울어.
B|Yên tâm, tui chọn phim hài. À mà… trời hết mưa rồi kìa.|걱정 마, 코미디로 고를게. 어 그런데… 저기 봐, 비가 그쳤네.
A|Thôi kệ, đặt vé rồi thì đi luôn. Lần sau mình khỏi tin thông báo nữa!|에라 모르겠다, 표를 예매했으니까 그냥 가자. 다음부터는 알림을 믿지 말자!""",
'friend_10': """A|Bạn đang ở đâu vậy? Tui chờ ở quán nãy giờ gần một tiếng rồi.|너 지금 어디야? 내가 가게에서 아까부터 한 시간 가까이 기다렸어.
B|Chết rồi! Hôm nay là thứ năm hả? Tui tưởng mai mới là thứ năm.|큰일 났다! 오늘이 목요일이야? 나는 내일이 목요일인 줄 알았어.
A|Chính xác là thứ năm, bảy giờ tối, đúng như bạn hẹn.|정확히 목요일 저녁 7시야. 네가 약속한 그대로.
B|Tui tệ quá. Bạn đừng tức nha, tui chạy qua liền.|내가 정말 못됐다. 화내지 마, 지금 바로 달려갈게.
A|Tui hổng tức, chỉ đói thôi. Tui uống hết ba ly trà đá rồi đó.|화난 건 아니고 배가 고플 뿐이야. 아이스티를 벌써 세 잔이나 마셨어.
B|Tui thề là lần này tui quên thiệt chứ hổng phải cố ý.|맹세하는데 이번에는 정말 잊어버린 거지 일부러 그런 게 아니야.
A|Lần trước bạn cũng nói y như vậy.|지난번에도 너는 똑같이 말했어.
B|Lần trước là tại kẹt xe. Lần này mới là quên.|지난번은 길이 막혀서였고, 잊어버린 건 이번이 처음이야.
A|Nghe tào lao quá. Vậy theo bạn thì tui nên phạt bạn sao đây?|말도 안 되는 소리야. 그럼 네 생각에는 내가 너한테 어떤 벌을 줘야 할까?
B|Bữa nay tui bao hết. Bạn muốn ăn gì cũng được, bạn xứng đáng mà.|오늘은 내가 다 살게. 먹고 싶은 건 뭐든 먹어. 너는 그럴 자격이 있어.
A|Gì cũng được hả? Vậy tui kêu món mắc nhất trong quán.|뭐든지? 그럼 이 가게에서 제일 비싼 걸 시킬게.
B|Làm ơn chừa cho tui tiền đi xe về nha.|제발 내가 집에 갈 차비는 남겨 줘.
A|Còn tùy bạn tới sớm hay muộn. Mỗi phút là thêm một món.|그건 네가 일찍 오느냐 늦게 오느냐에 달렸어. 1분마다 메뉴가 하나씩 늘어나.
B|Trời ơi, tui đang chạy nè! Năm phút nữa tới!|아이고, 지금 달리고 있어! 5분 뒤에 도착해!
A|Vậy là thêm năm món. Tui ghi vô điện thoại rồi đó.|그럼 다섯 가지 추가네. 벌써 휴대폰에 적어 놨어.
B|Lần sau tui sẽ để ba cái báo thức, một cái ghi «bạn tui đang đói»!|다음에는 알람을 세 개 맞춰 놓을게. 하나에는 «내 친구가 배고파하고 있다»라고 적어서!""",
}

# ── 12-03 밤 2차: 남은 상황 3편(friend_04·06·09). Claude 가 씀. ──
EP.update({
'friend_04': ['đáng lẽ', 'tha thứ', 'vừa mới', 'bánh xe', 'tháo', 'xử lý', 'hậu quả', 'thì ra'],
'friend_06': ['thảo mộc', 'gom', 'hai trăm', 'năm mươi', 'tham lam', 'ăn uống', 'đầy đủ', 'giới hạn'],
'friend_09': ['gọi là', 'ví dụ', 'ý nghĩa', 'hiệu quả', 'vâng', 'thế nào', 'một tí', 'không chỉ'],
})
T.update({
'friend_04': """A|Bạn ơi, tui đem trả chiếc xe đạp nè. Đáng lẽ tui phải trả từ hôm qua, xin lỗi nha.|저기, 자전거 돌려주러 왔어. 원래 어제 돌려줬어야 했는데 미안해.
B|Hổng sao. Mà sao mặt bạn giống người có tội lỗi gì vậy?|괜찮아. 그런데 네 얼굴이 왜 무슨 죄지은 사람 같아?
A|Thì... có một chuyện nhỏ. Bạn hứa tha thứ cho tui trước đi.|그게... 작은 일이 하나 있어. 먼저 나를 용서하겠다고 약속해 줘.
B|Chưa nghe mà đòi tha. Nói đi, xe bị sao?|듣지도 않았는데 봐 달라고 하네. 말해 봐, 자전거가 어떻게 됐어?
A|Hôm qua tui chạy ngang chợ thì cái bánh xe sau cán trúng đinh.|어제 시장 앞을 지나가다가 뒷바퀴가 못을 밟았어.
B|Trời. Rồi bạn xử lý sao?|저런. 그래서 어떻게 처리했어?
A|Tui dắt bộ hai cây số tới tiệm. Chú thợ tháo bánh xe ra vá, vặn lại mấy con ốc luôn.|수리점까지 2킬로미터를 끌고 걸어갔어. 수리하는 아저씨가 바퀴를 빼서 때우고 나사도 몇 개 다시 조여 주셨어.
B|Vậy là xong rồi mà. Có gì đâu mà phải tha thứ?|그럼 다 끝난 거잖아. 용서하고 말고 할 게 뭐가 있어?
A|Chưa hết. Lúc dắt bộ, sợi dây thắng bị đứt, tui cũng nhờ chú thay luôn.|아직 안 끝났어. 끌고 가다가 브레이크 줄이 끊어져서 그것도 아저씨한테 갈아 달라고 했어.
B|Dây thắng đó cũ lắm rồi, tui tính thay lâu rồi mà làm biếng.|그 브레이크 줄은 아주 낡았어. 오래전부터 갈려고 했는데 귀찮아서 안 했어.
A|Rồi chú thấy cái yên có vết rách nên dán lại. Tui thấy dơ nên rửa xe luôn.|그리고 아저씨가 안장에 찢어진 자국이 있는 걸 보고 붙여 주셨어. 나는 더러워 보여서 세차도 했어.
B|Khoan. Thì ra chiếc xe bóng loáng ngoài kia là xe tui hả? Tui tưởng xe ai.|잠깐. 알고 보니 저기 밖에 있는 번쩍번쩍한 자전거가 내 거야? 남의 자전거인 줄 알았어.
A|Xe bạn đó. Tui sợ bạn giận nên nhờ chú siết lại hết, gỡ luôn mấy miếng dán cũ.|네 자전거야. 네가 화낼까 봐 아저씨한테 전부 다시 조여 달라고 하고 낡은 스티커도 다 떼어 냈어.
B|Trời đất, mượn xe cũ mà trả xe mới. Hậu quả vậy thì bạn mượn nốt cái xe máy của tui luôn đi.|세상에, 헌 자전거를 빌려 가서 새 자전거를 돌려주네. 결과가 이러면 내 오토바이까지 마저 빌려 가.
A|Thôi, xe máy thì tui hổng dám. Tui vừa mới hết tiền vì chiếc xe đạp nè.|아니야, 오토바이는 엄두가 안 나. 이 자전거 때문에 방금 돈이 다 떨어졌어.
B|Vậy để tui trả tiền sửa. Mà lần sau có mượn thì làm ơn cán đinh tiếp giùm tui nha!|그럼 수리비는 내가 낼게. 그런데 다음에 또 빌리면 제발 못을 또 밟아 줘!""",
'friend_06': """B|Bạn cầm cái giỏ nha. Bữa nay mình mua đồ nấu lẩu, tui ghi danh sách đầy đủ rồi.|네가 바구니를 들어. 오늘은 전골 재료를 살 거야. 목록은 빠짐없이 적어 놨어.
A|Rồi. Đầu tiên là gì?|알았어. 맨 처음은 뭐야?
B|Thịt heo, nửa ký. Rồi tới rau: rau muống, rau húng, thêm mấy củ cà rốt.|돼지고기 반 킬로그램. 그다음은 채소야. 공심채, 박하, 그리고 당근 몇 개.
A|Cô ơi, cà rốt bao nhiêu một ký vậy cô?|아주머니, 당근은 1킬로그램에 얼마예요?
B|Bạn hỏi giá giỏi ghê. Mà nhớ trả giá nha, đừng có gật đầu liền.|값을 묻는 건 아주 잘하네. 그런데 꼭 깎아야 해. 바로 고개를 끄덕이지 말고.
A|Cô nói hai chục. Tui trả mười lăm, cô cười rồi bán luôn.|아주머니가 2만 동이라고 하셨어. 내가 만 오천 동을 불렀더니 웃으면서 그냥 파셨어.
B|Giỏi! Giờ qua hàng nước, mua trà thảo mộc với nước sâm uống cho mát.|잘했어! 이제 음료 가게로 가서 시원하게 마실 허브차랑 약초차를 사자.
A|Khoan, tui thấy có bán xoài. Mua một thùng đi, rẻ lắm, năm mươi ngàn thôi.|잠깐, 망고를 파는 게 보여. 한 상자 사자. 아주 싸, 5만 동밖에 안 해.
B|Một thùng? Nhà có hai đứa, ăn tới tháng sau hả?|한 상자? 집에 둘뿐인데 다음 달까지 먹으려고?
A|Thì bỏ tủ lạnh, ăn từ từ. Thêm trái sầu riêng kia nữa.|냉장고에 넣고 천천히 먹으면 되지. 저기 두리안도 하나 더 사자.
B|Bạn tham lam vừa thôi. Tiền chợ bữa nay giới hạn là hai trăm ngàn đó.|욕심 좀 그만 부려. 오늘 장 볼 돈은 20만 동까지야.
A|Hai trăm thôi hả? Vậy mà tui gom gần đầy giỏ rồi.|20만 동밖에 안 돼? 그런데 나는 벌써 바구니를 거의 가득 채웠어.
B|Đưa tui coi. Trời, bánh tráng, kẹo dừa, khô mực... mấy thứ này đâu có nấu lẩu được.|보여 줘 봐. 세상에, 라이스페이퍼, 코코넛 사탕, 마른오징어... 이런 건 전골에 못 넣잖아.
A|Thì ăn trong lúc chờ lẩu sôi. Chuyện ăn uống là phải tính xa.|전골이 끓는 동안 먹으면 되지. 먹는 일은 멀리 내다봐야 해.
B|Thôi được, giữ lại kẹo dừa, mấy thứ kia trả lại. Mà dầu ăn nhà mình hết rồi, bạn đi lấy đi.|알았어, 코코넛 사탕은 남기고 나머지는 돌려놔. 그런데 우리 집 식용유가 떨어졌으니까 네가 가서 가져와.
A|Rồi. Mà tui đi một mình thì lúc quay lại cái giỏ đầy nữa đó, bạn chịu hông?|알았어. 그런데 나 혼자 가면 돌아올 때 바구니가 또 가득 찰 텐데 괜찮겠어?""",
'friend_09': """A|Bạn ơi, tui coi phim Hà Nội mà nghe hổng hiểu. Người ta nói «vâng» hoài, là gì vậy?|저기, 하노이 영화를 봤는데 못 알아듣겠어. 사람들이 자꾸 «vâng»이라고 하던데 그게 뭐야?
B|«Vâng» là «dạ» đó. Người miền Bắc nói «vâng», trong này mình nói «dạ».|«vâng»은 «dạ»야. 북부 사람들은 «vâng»이라고 하고 여기서는 «dạ»라고 해.
A|Chà, vậy mà tui tưởng là tên người. Còn «thế nào» là sao?|이야, 나는 사람 이름인 줄 알았어. 그럼 «thế nào»는 뭐야?
B|Là «sao» đó. Ví dụ ngoài đó hỏi «Thế nào rồi?», trong này hỏi «Sao rồi?».|«sao»야. 예를 들면 거기서는 «Thế nào rồi?»라고 묻고 여기서는 «Sao rồi?»라고 물어.
A|Ý nghĩa giống nhau mà chữ khác hết trơn. Còn «bố mẹ»?|뜻은 같은데 말이 완전히 다르네. 그럼 «bố mẹ»는?
B|Là «ba mẹ». Còn nhiều lắm: «một tí» là «một chút», «mồm» là «miệng», «nhá» là «nha».|«ba mẹ»야. 아직 많아. «một tí»는 «một chút»이고 «mồm»은 «miệng»이고 «nhá»는 «nha»야.
A|Trời, vậy là tui phải học hai thứ tiếng Việt hả?|세상에, 그럼 나는 베트남어를 두 가지나 배워야 해?
B|Đâu cần. Bạn nói giọng Nam, người Bắc vẫn hiểu. Mỗi vùng có cách nói riêng thôi.|그럴 필요 없어. 네가 남부 말투로 말해도 북부 사람들은 알아들어. 고장마다 말하는 방식이 따로 있을 뿐이야.
A|Vậy cái này gọi là gì? Tui chỉ biết chỉ tay thôi.|그럼 이건 뭐라고 불러? 나는 손가락으로 가리킬 줄밖에 몰라.
B|Trong này gọi là «muỗng», ngoài Bắc gọi là «thìa». Mà tới lượt bạn dạy tui tiếng Anh rồi đó.|여기서는 «muỗng»이라고 하고 북부에서는 «thìa»라고 해. 그런데 이제 네가 나한테 영어를 가르쳐 줄 차례야.
A|Được. Bạn muốn học câu gì?|좋아. 무슨 말을 배우고 싶어?
B|Câu nào để nói với khách nước ngoài ở quán tui. Tui không chỉ muốn chào mà còn muốn mời họ ăn thử.|우리 가게에 오는 외국 손님한테 할 말이면 좋겠어. 인사만 하는 게 아니라 맛보라고 권하고도 싶어.
A|Vậy mỗi ngày tui dạy bạn một câu, bạn dạy tui một chữ miền Bắc. Học vậy mới hiệu quả.|그럼 날마다 내가 너한테 한 문장을 가르치고 너는 나한테 북부 말을 하나씩 가르쳐 줘. 그렇게 배워야 효과가 있어.
B|Chịu. Mà hửm, sao bạn muốn học tiếng Bắc dữ vậy?|좋아. 그런데 음, 왜 그렇게 북부 말을 배우고 싶어 해?
A|Tại tháng sau tui đi Hà Nội chơi. Tui sợ ra đó kêu «muỗng» người ta đưa tui cái khác.|다음 달에 하노이에 놀러 가거든. 거기서 «muỗng»을 달라고 했다가 다른 걸 받을까 봐 걱정돼.
B|Yên tâm. Cùng lắm thì bạn chỉ tay như cũ, cách đó ở vùng nào cũng hiểu hết á!|걱정 마. 정 안 되면 예전처럼 손가락으로 가리켜. 그 방법은 어느 고장에서든 다 통해!""",
})
