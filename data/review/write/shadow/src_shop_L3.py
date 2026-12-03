"""새 프롬프트 형식 L3 회화 — 주제 「쇼핑·맛집」 6편. Claude 가 씀(2026-12-03). 한 줄 두세 문장까지, 16줄.
가게 주인·점원과는 cô–con, chị–em, 친구끼리는 tui·bạn."""
EP = {
'shop_01': ['bộ đồ', 'trang phục', 'giá trị', 'gỗ', 'rút', 'chính xác', 'hợp lý', 'chấp nhận'],
'shop_03': ['búp bê', 'trang trí', 'mẫu', 'ngựa', 'thuyền', 'cặp', 'tùy', 'nhét'],
'shop_04': ['bánh xèo', 'sò', 'que', 'bột', 'đốt', 'chờ đợi', 'xứng đáng', 'thúi'],
'shop_05': ['chờ đợi', 'ngôi sao', 'hình ảnh', 'công nhận', 'tranh thủ', 'đống', 'vô cùng', 'biết đâu'],
'shop_09': ['dưa hấu', 'chùm', 'ruột', 'sạch', 'ép', 'lừa', 'tin tưởng', 'ngược'],
'shop_10': ['tiền bạc', 'chính xác', 'phức tạp', 'giải quyết', 'tức là', 'bạn bè', 'sòng phẳng', 'lâu lâu'],
}
T = {
'shop_01': """A|Cô ơi, bộ đồ bà ba này bao nhiêu vậy cô?|아주머니, 이 아오바바 한 벌은 얼마예요?
B|Bốn trăm rưỡi nha con. Vải lụa thiệt đó, mặc mát lắm.|45만 동이야. 진짜 비단이라서 입으면 아주 시원해.
A|Mắc quá cô ơi. Con chỉ mua mặc chụp hình thôi mà.|너무 비싸요. 사진 찍을 때만 입으려고 사는 건데요.
B|Trang phục truyền thống mà con, đồ có giá trị chứ đâu phải đồ chợ.|전통 옷이잖아. 시장 물건이 아니라 값진 물건이야.
A|Mà đây là chợ mà cô.|그런데 여기가 시장이잖아요.
B|Ờ ha. Thôi, con nói tiếng Việt giỏi, cô bớt còn bốn trăm.|아 그렇네. 그럼 네가 베트남어를 잘하니까 40만 동으로 깎아 줄게.
A|Ba trăm được hông cô? Con mua thêm cái quạt gỗ này nữa.|30만 동은 안 돼요? 이 나무 부채도 하나 더 살게요.
B|Ba trăm thì cô lỗ. Con nói giá hợp lý chút đi.|30만 동이면 내가 손해야. 좀 알맞은 값을 불러 봐.
A|Vậy ba trăm rưỡi, luôn cái quạt. Chính xác là con chỉ còn bấy nhiêu thôi.|그럼 부채까지 해서 35만 동이요. 정확히 그만큼밖에 안 남았어요.
B|Con cho cô coi bóp thử.|지갑을 한번 보여 줘 봐.
A|Dạ nè cô. Con rút hết ra rồi đó, còn ba trăm rưỡi với hai ngàn.|여기요. 다 꺼냈어요. 35만 동이랑 2천 동이 남았어요.
B|Trời, thiệt luôn. Vậy rồi con đi xe về bằng gì?|세상에, 정말이네. 그럼 집에는 뭘 타고 가?
A|Con đi bộ. Nhà con gần đây thôi.|걸어서요. 집이 이 근처예요.
B|Thôi được, cô chấp nhận. Coi như mở hàng cho con.|알았어, 받아들일게. 네가 개시해 주는 셈 치자.
A|Dạ con cảm ơn cô. Mặc vô đẹp là con quay lại khoe cô liền.|감사합니다. 입어 보고 예쁘면 바로 다시 와서 자랑할게요.
B|Nhớ nha. Mà lần sau con đem nhiều tiền chút, cô còn nón lá đẹp lắm!|꼭이야. 그런데 다음에는 돈을 좀 넉넉히 가져와. 예쁜 농라도 있거든!""",
'shop_03': """B|Con cứ coi thoải mái nha. Mua quà đem về hả?|편하게 구경해. 가져갈 선물을 사려고?
A|Dạ. Con muốn mua quà cho mấy đứa bạn, mà hổng biết chọn cái gì.|네. 친구들 선물을 사고 싶은데 뭘 골라야 할지 모르겠어요.
B|Bạn con là con trai hay con gái?|친구들이 남자야, 여자야?
A|Dạ có cả hai. Tổng cộng sáu đứa.|둘 다 있어요. 모두 여섯 명이에요.
B|Vậy con coi mấy con búp bê mặc áo dài này. Con gái thích lắm.|그럼 아오자이를 입은 이 인형들을 봐. 여자아이들이 아주 좋아해.
A|Dễ thương ghê. Còn mẫu nào cho con trai hông cô?|정말 귀여워요. 남자한테 줄 만한 것도 있어요?
B|Có con ngựa gỗ, hay chiếc thuyền nhỏ này. Để trang trí bàn làm việc đẹp lắm.|나무 말이 있고 이 작은 배도 있어. 책상을 꾸미기에 아주 예뻐.
A|Chiếc thuyền đẹp ghê. Cái này làm bằng tay hả cô?|배가 정말 예뻐요. 이건 손으로 만든 거예요?
B|Bằng tay hết. Chồng cô làm đó, một chiếc mất hai ngày.|전부 손으로 만들었어. 우리 남편이 만드는데 하나에 이틀이 걸려.
A|Vậy con lấy ba chiếc thuyền, ba con búp bê.|그럼 배 세 개랑 인형 세 개를 살게요.
B|Mua vậy thì cô tặng con một cặp đũa. Màu nào tùy con chọn.|그렇게 사면 젓가락 한 벌을 덤으로 줄게. 색은 네가 마음대로 골라.
A|Dạ con cảm ơn cô. Mà cô gói kỹ giùm con nha, con sợ gãy.|감사합니다. 그런데 꼼꼼하게 싸 주세요. 부러질까 봐 걱정돼요.
B|Yên tâm. Cô bọc giấy rồi con nhét vô giữa đống quần áo là an toàn.|걱정 마. 내가 종이로 쌀 테니까 옷 더미 한가운데에 끼워 넣으면 안전해.
A|Dạ. Mà vali của con nhỏ lắm, hổng biết có nhét hết hông.|네. 그런데 제 여행 가방이 아주 작아서 다 들어갈지 모르겠어요.
B|Vậy cô bán luôn cho con cái túi vải này, đẹp mà rẻ.|그럼 이 천 가방도 팔게. 예쁘고 싸.
A|Trời, cô bán hàng giỏi quá. Con vô mua quà cho bạn mà giờ thành mua cho con luôn rồi!|세상에, 장사를 정말 잘하시네요. 친구 선물을 사러 들어왔는데 이제는 제 것까지 사게 됐어요!""",
'shop_04': """A|Cô ơi, cho con một cái bánh xèo. Con chờ có lâu hông cô?|아주머니, 반쌔오 하나 주세요. 오래 기다려야 해요?
B|Năm phút thôi con. Cô mới đốt lò lại, bột cũng mới pha.|5분이면 돼. 방금 화덕에 불을 다시 지폈고 반죽도 새로 갰어.
A|Dạ. Mà mấy que này là gì vậy cô? Thơm quá.|네. 그런데 이 꼬치들은 뭐예요? 냄새가 정말 좋아요.
B|Thịt nướng đó. Còn kia là sò nướng mỡ hành, ăn thử hông con?|숯불구이 고기야. 저쪽은 파기름을 얹은 조개구이인데 먹어 볼래?
A|Dạ cho con hai que thịt với một dĩa sò luôn.|고기 꼬치 두 개랑 조개 한 접시도 주세요.
B|Được. Con ăn cay được hông?|그래. 매운 건 먹을 수 있어?
A|Dạ chút xíu thôi cô. Lần trước con ăn cay quá, khóc luôn.|조금만요. 지난번에는 너무 맵게 먹어서 울었어요.
B|Ha ha. Vậy cô để ớt riêng. Mà con có ăn mắm tôm hông?|하하. 그럼 고추는 따로 줄게. 그런데 맘똠은 먹어?
A|Mắm tôm là cái gì vậy cô?|맘똠이 뭐예요?
B|Cái chén màu tím này nè. Ngửi thì hơi thúi mà ăn là ghiền.|여기 보라색 종지에 담긴 거야. 냄새는 좀 고약한데 먹으면 중독돼.
A|Con ngửi thử… Trời ơi! Cái này ăn được thiệt hả cô?|한번 맡아 볼게요… 세상에! 이걸 정말 먹을 수 있어요?
B|Được chứ. Người mới ăn ai cũng nói y như con vậy.|그럼. 처음 먹는 사람은 다 너처럼 말해.
A|Thôi con xin nước mắm thường thôi cô.|저는 그냥 보통 느억맘으로 주세요.
B|Ừ, từ từ rồi quen. Bánh xèo xong rồi nè, ăn nóng mới ngon.|그래, 천천히 익숙해질 거야. 반쌔오 다 됐어, 뜨거울 때 먹어야 맛있어.
A|Dạ ngon quá cô ơi! Năm phút chờ đợi hoàn toàn xứng đáng.|정말 맛있어요! 5분 기다린 보람이 충분히 있어요.
B|Vậy bữa sau con thử chấm mắm tôm một miếng, ăn được là cô cho thêm một que!|그럼 다음에는 맘똠에 한 점 찍어 먹어 봐. 먹을 수 있으면 꼬치 하나를 더 줄게!""",
'shop_05': """A|Bạn ơi, đây là cuối hàng hả? Hàng dài dữ vậy.|저기요, 여기가 줄 끝이에요? 줄이 엄청 기네요.
B|Đúng rồi. Tui đứng đây hai mươi phút rồi mà mới nhích được chút xíu.|맞아요. 저는 여기 20분째 서 있는데 아주 조금밖에 못 움직였어요.
A|Quán này nổi tiếng lắm hả?|이 가게가 그렇게 유명해요?
B|Nổi tiếng vô cùng. Tuần trước có một ngôi sao tới ăn rồi đăng hình ảnh lên mạng.|엄청나게 유명해요. 지난주에 스타 한 명이 와서 먹고 사진을 인터넷에 올렸어요.
A|Hèn chi. Tui thì đi ngang thấy đông nên đứng thử.|어쩐지. 저는 지나가다가 사람이 많아서 한번 서 봤어요.
B|Bạn hổng biết bán gì mà cũng xếp hàng hả?|뭘 파는지도 모르면서 줄을 서신 거예요?
A|Ừ. Tui nghĩ đông vậy thì chắc phải ngon.|네. 이렇게 붐비면 분명히 맛있을 거라고 생각했어요.
B|Ha ha, công nhận bạn gan. Ở đây bán bún bò, nước lèo nấu mười hai tiếng.|하하, 배짱 좋으시다는 건 인정해요. 여기는 분보를 파는데 국물을 열두 시간 끓여요.
A|Nghe là thấy đói rồi. Mà chờ đợi vầy thì tới trưa mới được ăn quá.|듣기만 해도 배가 고프네요. 그런데 이렇게 기다리면 점심때가 돼야 먹겠어요.
B|Tui tranh thủ coi thực đơn trước nè. Bạn coi chung đi.|저는 틈을 내서 메뉴판을 미리 보고 있어요. 같이 보세요.
A|Cảm ơn bạn. Tô đặc biệt có gì khác tô thường?|고마워요. 특 그릇은 보통 그릇이랑 뭐가 달라요?
B|Có thêm một đống thịt với giò. Ăn xong khỏi ăn tối luôn.|고기랑 족발이 한 무더기 더 들어가요. 먹고 나면 저녁을 안 먹어도 돼요.
A|Vậy tui kêu tô đặc biệt. Chờ lâu vầy thì phải ăn cho đáng.|그럼 저는 특으로 시킬게요. 이렇게 오래 기다렸으니 그만큼 먹어야죠.
B|Mà quán chỉ có bàn bốn người. Hay mình ngồi chung, biết đâu được vô sớm hơn.|그런데 이 가게는 4인용 탁자밖에 없어요. 우리 같이 앉을까요? 더 일찍 들어갈 수 있을지도 몰라요.
A|Ý hay đó. Hai người lạ xếp hàng chung, giờ ăn chung luôn.|좋은 생각이에요. 모르는 두 사람이 같이 줄을 서다가 이제 같이 먹기까지 하네요.
B|Ăn xong mà ngon thì mình cũng đăng hình lên mạng, cho hàng dài thêm nữa!|먹어 보고 맛있으면 우리도 사진을 인터넷에 올려요. 줄이 더 길어지게요!""",
'shop_09': """B|Trái cây tươi đây con ơi! Dưa hấu ngọt lắm, mua đi con.|싱싱한 과일이 왔어요! 수박이 아주 달아, 사 가.
A|Dưa hấu ngọt thiệt hông cô? Lần trước con mua ở chỗ khác, bổ ra ruột trắng hết.|수박이 정말 달아요? 지난번에 다른 데서 샀는데 잘라 보니 속이 다 하얬어요.
B|Vậy là con bị lừa rồi. Ở đây cô bổ cho con coi trước, hổng đỏ khỏi lấy tiền.|그럼 속은 거네. 여기서는 내가 먼저 잘라서 보여 줄게. 빨갛지 않으면 돈을 안 받아.
A|Dạ vậy thì con tin tưởng cô. Cô chọn giùm con một trái nhỏ nhỏ.|그럼 믿을게요. 작은 걸로 하나 골라 주세요.
B|Trái này nè. Con nghe cô gõ nha, kêu «bộp bộp» là chín.|이게 좋아. 내가 두드리는 소리를 들어 봐. «봅 봅» 소리가 나면 익은 거야.
A|Con nghe trái nào cũng kêu giống nhau hết cô ơi.|저한테는 다 똑같은 소리로 들려요.
B|Ha ha, bán ba chục năm mới nghe ra đó con. Nè, cô bổ, con coi ruột đi.|하하, 30년을 팔아야 그 소리가 들려. 자, 자를 테니까 속을 봐.
A|Ồ, đỏ thiệt! Cho con ăn thử một miếng được hông cô?|오, 정말 빨개요! 한 조각 먹어 봐도 돼요?
B|Ăn đi. Còn chùm nhãn này nữa, con thử luôn.|먹어. 이 용안 송이도 있으니까 같이 맛봐.
A|Ngọt quá. Mà nhãn này ăn sao vậy cô? Con cắn luôn cả vỏ hả?|정말 달아요. 그런데 이 용안은 어떻게 먹어요? 껍질째 깨물어요?
B|Trời, ngược rồi con! Bóc vỏ ra, ăn phần trắng bên trong, bỏ hột.|세상에, 거꾸로야! 껍질을 벗기고 안쪽 하얀 살을 먹고 씨는 버려.
A|Dạ. Ở nước con hổng có trái này nên con hổng biết.|네. 우리 나라에는 이 과일이 없어서 몰랐어요.
B|Hổng sao. Trái nào lạ con cứ hỏi, cô chỉ hết.|괜찮아. 낯선 과일이 있으면 뭐든 물어봐, 다 알려 줄게.
A|Vậy con lấy trái dưa với một ký nhãn. Cô rửa sạch giùm con luôn được hông?|그럼 수박 한 통이랑 용안 1킬로그램을 살게요. 깨끗이 씻어 주실 수도 있어요?
B|Được. Con muốn uống nước dưa thì cô ép luôn cho, thêm năm ngàn thôi.|그럼. 수박 주스를 마시고 싶으면 내가 바로 짜 줄게, 5천 동만 더 내면 돼.
A|Dạ ép luôn đi cô. Mai con dẫn bạn tới, để tụi nó khỏi cắn vỏ nhãn như con!|바로 짜 주세요. 내일은 친구들을 데려올게요. 걔들이 저처럼 용안 껍질을 깨물지 않게요!""",
'shop_10': """B|No quá. Tính tiền đi bạn, bữa nay hết bao nhiêu?|배부르다. 계산하자, 오늘은 모두 얼마야?
A|Chính xác là năm trăm sáu chục ngàn. Mình chia đôi hả?|정확히 56만 동이야. 우리 반씩 낼까?
B|Khoan, chia đôi sao được. Bạn ăn có một tô, tui ăn hai tô lận.|잠깐, 어떻게 반씩 내. 너는 한 그릇만 먹었고 나는 두 그릇이나 먹었잖아.
A|Có sao đâu, bạn bè mà. Tính kỹ chi cho phức tạp.|뭐 어때, 친구 사이인데. 뭘 복잡하게 꼼꼼히 따져.
B|Hổng được. Chuyện tiền bạc phải sòng phẳng thì chơi với nhau mới lâu.|안 돼. 돈 문제는 깔끔해야 오래 사귈 수 있어.
A|Vậy bạn muốn giải quyết sao?|그럼 어떻게 해결하고 싶어?
B|Ai ăn gì trả nấy. Tức là tui trả hai tô với ly nước mía.|각자 먹은 만큼 내자. 그러니까 나는 두 그릇이랑 사탕수수 주스 한 잔 값을 낼게.
A|Còn dĩa gỏi cuốn mình ăn chung thì sao?|우리가 같이 먹은 고이꾸온 한 접시는?
B|Dĩa đó sáu cuốn. Bạn ăn hai, tui ăn bốn.|그건 여섯 개였어. 네가 두 개를 먹고 내가 네 개를 먹었어.
A|Trời, bạn đếm luôn hả? Vậy còn chén nước chấm?|세상에, 그걸 다 셌어? 그럼 소스 종지는?
B|Nước chấm thì quán cho, khỏi tính.|소스는 가게에서 그냥 주는 거니까 안 따져도 돼.
A|Tính vầy tui nhức đầu quá. Thôi bữa nay tui trả hết, lần sau tới lượt bạn.|이렇게 따지니까 머리가 아프다. 그냥 오늘은 내가 다 내고 다음에는 네가 내.
B|Cũng được. Nhưng lần sau là lâu lâu mới có, lỡ tui quên thì sao?|그것도 괜찮지. 그런데 다음이 언제 올지 모르는데 내가 잊어버리면 어떡해?
A|Tui ghi vô điện thoại. Bạn mà quên là tui gửi hình hóa đơn liền.|내가 휴대폰에 적어 둘게. 네가 잊어버리면 바로 영수증 사진을 보낼 거야.
B|Chốt. Vậy lần sau mình ăn quán nào rẻ rẻ thôi nha.|좋아, 정했어. 그럼 다음에는 좀 싼 가게에서 먹자.
A|Hổng được, lần sau tui chọn quán. Tui cũng sẽ ăn hai tô cho sòng phẳng!|안 돼, 다음에는 내가 가게를 고를 거야. 깔끔하게 나도 두 그릇을 먹을 거야!""",
}
