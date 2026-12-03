"""새 프롬프트 형식 L2 회화 — 주제 「친구」 10편. Claude 가 쓴 밑글(2026-12-03). 친구끼리는 tui·bạn, 남녀 같음."""
EP = {
'friend_01': ['có gì vui hông', 'ngán', 'nghe được đó', 'bao', 'chốt'],
'friend_02': ['tới chơi', 'đừng khách sáo', 'tự nhiên', 'no muốn xỉu', 'bữa khác'],
'friend_03': ['bí mật', 'lỡ miệng', 'giả bộ', 'lộ hết trơn', 'coi như'],
'friend_04': ['trả lại', 'để quên', 'hổng sao đâu', 'xài đỡ', 'huề'],
'friend_05': ['buồn hiu', 'có chuyện gì', 'kệ đi', 'nói ra cho nhẹ', 'có tui đây'],
'friend_06': ['ghi ra giấy', 'đang giảm giá', 'mua dư', 'lố tiền', 'để dành'],
'friend_07': ['coi nè', 'nhắm mắt', 'mắc cười', 'xóa giùm', 'kỷ niệm'],
'friend_08': ['mưa bự', 'hủy', 'tiếc ghê', 'hay là', 'vậy cũng vui'],
'friend_09': ['cỡ nào', 'lặp lại', 'gần đúng', 'líu lưỡi', 'từ từ'],
'friend_10': ['quên mất tiêu', 'chờ nãy giờ', 'tại tui hết', 'lần này thôi', 'nhớ đời'],
}
T = {
'friend_01': """A|Cuối tuần này có gì vui hông?|이번 주말에 뭐 재미있는 일 없어?
B|Chưa biết nữa. Ở nhà hoài cũng ngán.|아직 모르겠어. 집에만 있는 것도 지겨워.
A|Hay là mình đi Vũng Tàu?|우리 붕따우에 갈까?
B|Nghe được đó. Đi bằng gì?|그거 괜찮네. 뭘 타고 가?
A|Đi xe máy. Bạn chở tui.|오토바이로. 네가 나를 태워.
B|Ủa, sao hổng phải bạn chở?|어, 왜 네가 안 태우고?
A|Tại tui đâu có biết chạy xe.|나는 오토바이를 못 타잖아.
B|Vậy tui chở, bạn bao ăn hải sản nha.|그럼 내가 태울 테니까 네가 해산물을 사.
A|Bao luôn. Mà ăn ít ít thôi nha.|살게. 대신 조금만 먹어.
B|Hổng dám hứa. Tui ăn khỏe lắm.|약속은 못 해. 나 많이 먹거든.
A|Thôi kệ, chốt nha. Sáu giờ sáng đi.|에라 모르겠다, 정한 거다. 아침 6시에 가자.
B|Sáu giờ hả? Vậy bạn phải gọi tui dậy đó.|6시? 그럼 네가 나를 깨워 줘야 해.""",
'friend_02': """B|Vô đi, vô đi. Nhà tui hơi chật nha.|들어와, 들어와. 우리 집이 좀 좁아.
A|Đâu có, nhà đẹp mà. Tui có mua ít trái cây nè.|아니야, 집 예쁜데. 과일을 조금 사 왔어.
B|Trời, tới chơi thôi, mua chi cho tốn tiền.|아이고, 그냥 놀러 오면 되지, 뭘 돈 들여 사 와.
A|Có gì đâu. Má bạn có nhà hông?|별것 아니야. 어머니는 집에 계셔?
B|Có, má đang nấu cơm. Má ơi, bạn con tới rồi nè!|응, 밥하고 계셔. 엄마, 내 친구 왔어요!
A|Dạ con chào cô. Thơm quá trời luôn.|안녕하세요. 냄새가 정말 좋아요.
B|Má nói bạn đừng khách sáo, cứ tự nhiên như ở nhà.|엄마가 어려워하지 말고 집처럼 편하게 있으래.
A|Vậy tui ăn thiệt đó nha.|그럼 나 진짜로 먹는다.
B|Ăn đi. Má tui mà thấy khách ăn ít là buồn lắm.|먹어. 우리 엄마는 손님이 적게 먹으면 서운해하셔.
A|Chén thứ ba rồi đó. Tui no muốn xỉu.|벌써 세 그릇째야. 배불러서 쓰러질 것 같아.
B|Chưa đâu, còn chè nữa.|아직 아니야, 째도 남았어.
A|Trời ơi… bữa khác tui tới, chắc phải nhịn đói trước một ngày.|아이고… 다음에 올 때는 하루 전부터 굶고 와야겠다.""",
'friend_03': """B|Nè, mai sinh nhật Lan đó. Mình làm bí mật nha.|있잖아, 내일이 란 생일이야. 우리 몰래 준비하자.
A|Được. Tui mua bánh kem, bạn mua bong bóng.|좋아. 내가 케이크를 살게, 너는 풍선을 사.
B|Rồi. Mà đừng có lỡ miệng nói với Lan nha.|알았어. 근데 란한테 말실수하지 마.
A|Yên tâm, tui kín miệng lắm.|걱정 마, 나 입 무거워.
B|Bữa trước bạn cũng nói vậy đó.|저번에도 그렇게 말했잖아.
A|Lần đó là tại Lan hỏi nhiều quá.|그때는 란이 자꾸 물어봐서 그런 거야.
B|Lần này Lan hỏi gì cũng giả bộ hổng biết nha.|이번에는 란이 뭘 물어도 모르는 척해.
A|Ủa, Lan nhắn tin nè: "Mai mấy giờ tới?"|어, 란이 문자를 보냈네. "내일 몇 시에 와?"
B|Hả? Sao Lan biết?|뭐? 란이 어떻게 알아?
A|Chết… hồi nãy tui gởi lộn hình bánh kem cho Lan.|아이고… 아까 케이크 사진을 란한테 잘못 보냈어.
B|Trời đất ơi, lộ hết trơn rồi!|세상에, 다 들켰잖아!
A|Thôi, coi như tiệc bí mật mà ai cũng biết đi.|됐어, 모두가 아는 비밀 파티인 걸로 하자.""",
'friend_04': """A|Nè, tui trả lại cây dù cho bạn.|자, 우산 돌려줄게.
B|Ủa, tui cho bạn mượn hồi nào vậy?|어, 내가 언제 빌려줬지?
A|Tháng trước, bữa mưa bự đó.|지난달, 비가 엄청 온 날.
B|À nhớ rồi. Tui tưởng tui để quên ở quán cà phê.|아, 기억났다. 카페에 두고 온 줄 알았어.
A|Xin lỗi nha, tui giữ lâu quá.|미안해, 너무 오래 갖고 있었네.
B|Hổng sao đâu. Mà sao cây dù ngắn hơn vậy?|괜찮아. 근데 우산이 왜 더 짧아졌어?
A|Ờ… tại gió bự quá, nó gãy một khúc.|어… 바람이 너무 세서 한 토막이 부러졌어.
B|Gãy rồi mà còn đem trả hả?|부러졌는데 그걸 돌려주는 거야?
A|Thì tui dán băng keo lại rồi. Xài đỡ được mà.|테이프로 붙였어. 그럭저럭 쓸 수 있어.
B|Thôi, bạn giữ luôn đi.|됐어, 그냥 네가 가져.
A|Vậy để tui mua cây mới cho bạn.|그럼 내가 새것을 사 줄게.
B|Khỏi. Bao tui ly trà sữa là huề.|됐어. 밀크티 한 잔 사면 퉁치는 거야.""",
'friend_05': """A|Sao bữa nay mặt buồn hiu vậy?|오늘 왜 그렇게 시무룩해?
B|Đâu có gì đâu.|아무것도 아니야.
A|Thôi, nhìn là biết. Có chuyện gì nói tui nghe.|에이, 보면 알아. 무슨 일인지 말해 봐.
B|Tui thi rớt bằng lái xe lần thứ ba rồi.|운전면허 시험에 세 번째로 떨어졌어.
A|Lần thứ ba hả? Rớt chỗ nào?|세 번째? 어디서 떨어졌어?
B|Chạy số tám. Tui chạy thành số sáu.|8자 코스. 내가 6자로 돌았어.
A|Phụt… xin lỗi, tui hổng cố ý cười.|풉… 미안, 일부러 웃은 건 아니야.
B|Thấy chưa, biết vậy tui hổng kể.|거봐, 이럴 줄 알았으면 말 안 했지.
A|Thôi kệ đi, nói ra cho nhẹ. Lần sau tui tập với bạn.|에이 괜찮아, 말하니까 속은 시원하잖아. 다음에는 내가 같이 연습해 줄게.
B|Bạn có biết chạy xe đâu.|너는 오토바이도 못 타잖아.
A|Thì tui đứng đếm số tám cho.|그럼 내가 서서 8자를 세어 줄게.
B|Ừ… cũng được. Có tui đây, có bạn đó, chắc lần bốn đậu.|응… 그것도 괜찮네. 나도 있고 너도 있으니까 네 번째에는 붙겠지.""",
'friend_06': """B|Bạn ghi ra giấy chưa? Mua gì?|종이에 적었어? 뭘 사?
A|Rồi. Trứng, sữa, mì gói, vậy thôi.|응. 계란, 우유, 라면, 그게 다야.
B|Ủa, bánh này đang giảm giá nè.|어, 이 과자 지금 할인 중이네.
A|Đâu có trong giấy.|종이에 없잖아.
B|Mua một tặng một đó. Hổng mua là lỗ.|하나 사면 하나 더 줘. 안 사면 손해야.
A|Thôi được, lấy một bịch.|알았어, 한 봉지만 집어.
B|Nước ngọt cũng giảm giá luôn nè.|음료수도 할인하네.
A|Bạn ơi, mình mua dư nhiều lắm rồi đó.|야, 우리 벌써 너무 많이 샀어.
B|Thêm chút kem nữa thôi.|아이스크림만 조금 더.
A|Rồi xong. Tính tiền chưa… Ủa, trứng với sữa đâu?|자, 끝. 계산은… 어, 계란이랑 우유는?
B|Chết, quên rồi. Mà lố tiền rồi, hết mua nổi.|아이고, 깜빡했다. 근데 돈이 넘쳐서 더는 못 사.
A|Vậy tối nay ăn bánh uống nước ngọt, trứng để dành mai mua.|그럼 오늘 저녁은 과자에 음료수고, 계란은 내일 사는 걸로 남겨 두자.""",
'friend_07': """A|Coi nè, hình đi Đà Lạt bữa trước.|이것 봐, 저번에 달랏 갔을 때 사진이야.
B|Đâu, đưa tui coi. Trời, đẹp ghê.|어디, 나도 보여 줘. 와, 진짜 예쁘다.
A|Tấm này chụp ở đồi thông nè.|이건 소나무 언덕에서 찍은 거야.
B|Ủa, sao tấm nào tui cũng nhắm mắt vậy?|어, 왜 사진마다 내가 눈을 감고 있어?
A|Tại bạn cứ chớp mắt lúc tui bấm máy.|내가 셔터를 누를 때마다 네가 눈을 깜빡여서 그래.
B|Tấm này còn há miệng nữa. Mắc cười quá.|이건 입까지 벌리고 있네. 너무 웃겨.
A|Tấm đó tui thích nhứt đó.|나는 그 사진이 제일 좋아.
B|Thôi, xóa giùm đi.|됐어, 지워 줘.
A|Xóa chi, để làm kỷ niệm.|왜 지워, 추억으로 남겨야지.
B|Kỷ niệm gì mà xấu dữ vậy.|무슨 추억이 이렇게 못생겼어.
A|Vậy lần sau đi nữa, chụp lại tấm đẹp hơn.|그럼 다음에 또 가서 더 잘 나온 걸 찍자.
B|Được. Mà lần sau tui đeo kính mát cho chắc.|좋아. 근데 다음에는 확실하게 선글라스를 쓸래.""",
'friend_08': """B|Alô, bạn ra khỏi nhà chưa?|여보세요, 집에서 나왔어?
A|Chưa, ngoài này mưa bự quá.|아직, 여기 비가 엄청 와.
B|Bên tui cũng vậy. Chắc phải hủy đi công viên rồi.|여기도 그래. 공원 가는 건 취소해야겠다.
A|Tiếc ghê. Tui chuẩn bị đồ ăn hết rồi.|진짜 아쉽다. 먹을 것도 다 준비했는데.
B|Bạn làm gì vậy?|뭘 만들었어?
A|Bánh mì kẹp với trứng luộc.|샌드위치랑 삶은 계란.
B|Trời, nghe là thấy đói.|아, 듣기만 해도 배고프다.
A|Hay là bạn qua nhà tui ăn?|아니면 네가 우리 집에 와서 먹을래?
B|Mưa vầy sao qua được.|비가 이렇게 오는데 어떻게 가.
A|Vậy mở điện thoại lên, mình vừa ăn vừa nói chuyện.|그럼 영상 통화를 켜고, 먹으면서 얘기하자.
B|Mà tui đâu có gì ăn.|근데 나는 먹을 게 없는데.
A|Thì bạn coi tui ăn. Vậy cũng vui mà.|그럼 너는 내가 먹는 걸 봐. 그것도 재미있잖아.""",
'friend_09': """B|Bữa nay tui dạy bạn một câu khó nha.|오늘은 내가 어려운 문장을 하나 가르쳐 줄게.
A|Khó cỡ nào? Tui mới học được ba tháng mà.|얼마나 어려운데? 나는 배운 지 석 달밖에 안 됐잖아.
B|Dễ thôi. Nói theo tui nha: "rắn".|쉬워. 따라 해 봐. "란(뱀)".
A|"Rắn."|"란."
B|Gần đúng rồi. Giờ nói: "lúa nếp là lúa nếp làng".|거의 맞아. 이제 이걸 말해 봐. "루어 넵 라 루어 넵 랑".
A|Lúa… nếp… Thôi, lặp lại chậm chậm giùm tui.|루어… 넵… 잠깐, 천천히 다시 말해 줘.
B|"Lúa nếp là lúa nếp làng."|"루어 넵 라 루어 넵 랑."
A|"Núa lếp nà núa lếp nàng."|"누어 렙 나 누어 렙 낭."
B|Ha ha, bạn líu lưỡi rồi!|하하, 혀가 꼬였네!
A|Câu này người Việt nói còn trật mà.|이건 베트남 사람도 틀리는 문장이잖아.
B|Ừ, tui cũng nói trật hoài. Thôi, từ từ tập.|응, 나도 맨날 틀려. 됐어, 천천히 연습하자.
A|Vậy mai tới lượt tui dạy bạn một câu khó của tui.|그럼 내일은 내가 어려운 문장을 하나 가르쳐 줄 차례야.""",
'friend_10': """A|Alô, bạn đang ở đâu vậy?|여보세요, 지금 어디야?
B|Tui ở nhà. Có chuyện gì hông?|집이야. 무슨 일 있어?
A|Bữa nay mình hẹn đi ăn bún chả mà.|오늘 우리 분짜 먹으러 가기로 했잖아.
B|Chết rồi… tui quên mất tiêu!|아이고… 완전히 까먹었다!
A|Tui chờ nãy giờ bốn chục phút rồi đó.|나 여태 40분이나 기다렸어.
B|Xin lỗi, xin lỗi. Tại tui hết.|미안, 미안. 다 내 잘못이야.
A|Tui ăn hết một tô rồi nè.|나 벌써 한 그릇을 다 먹었어.
B|Vậy chờ tui mười phút, tui chạy ra liền.|그럼 10분만 기다려, 바로 나갈게.
A|Thôi khỏi, tui no rồi.|됐어, 배불러.
B|Đừng giận mà. Lần này thôi, tui hứa.|화내지 마. 이번 한 번뿐이야, 약속할게.
A|Vậy bữa sau bạn bao, hai tô luôn.|그럼 다음에는 네가 사, 두 그릇으로.
B|Ba tô cũng được. Tui ghi vô điện thoại rồi, lần này nhớ đời.|세 그릇도 좋아. 휴대폰에 적어 놨어, 이번에는 평생 안 잊을게.""",
}
