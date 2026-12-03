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

# ── 12-03 밤 2차: 남은 상황 4편(shop_02·06·07·08). Claude 가 씀. shop_08 점원은 em, 손님은 {anh}. ──
EP.update({
'shop_02': ['vừa rồi', 'thủ tục', 'đảm bảo', 'mã', 'tạm thời', 'cửa hàng', 'gọn', 'thực hiện'],
'shop_06': ['đáng lẽ', 'thì ra', 'vừa rồi', 'phục vụ', 'tội nghiệp', 'làm ơn', 'trở lại', 'hân hạnh'],
'shop_07': ['bún quậy', 'siêu tốc', 'mã', 'năm mươi', 'tầm', 'liên lạc', 'kèo', 'ăn uống'],
'shop_08': ['tủ', 'thùng', 'hai trăm', 'chứa', 'rác', 'sạch sẽ', 'bất cứ', 'mau'],
})
T.update({
'shop_02': """A|Chị ơi, em muốn đổi cái áo này. Hôm qua em mua ở đây mà về mặc thì chật quá.|저기요, 이 옷을 바꾸고 싶어요. 어제 여기서 샀는데 집에 가서 입어 보니까 너무 꽉 껴요.
B|Dạ được em. Em còn giữ hóa đơn hông?|네, 돼요. 영수증은 갖고 계세요?
A|Dạ còn. Em chưa cắt mác luôn, mới mặc thử đúng một lần.|네, 있어요. 상표도 안 뗐어요. 딱 한 번 입어 봤을 뿐이에요.
B|Vậy là đổi được. Thủ tục gọn lắm, em chờ chị kiểm tra mã hàng chút nha.|그럼 바꿀 수 있어요. 절차는 아주 간단해요. 상품 번호를 확인할 테니까 잠깐만 기다리세요.
A|Dạ. Em mặc cỡ vừa mà chật, chắc phải lấy cỡ lớn.|네. 중간 치수를 입었는데 끼니까 큰 치수로 가져가야 할 것 같아요.
B|Tiếc quá, mẫu này cỡ lớn tạm thời hết hàng rồi em. Vừa rồi có khách lấy cái cuối cùng.|아쉽지만 이 디자인은 큰 치수가 지금 다 떨어졌어요. 방금 손님 한 분이 마지막 한 장을 가져가셨어요.
A|Trời. Vậy em phải làm sao chị?|저런. 그럼 저는 어떻게 해야 해요?
B|Có hai cách. Một là em chờ thứ sáu hàng về. Hai là em đổi qua mẫu khác cùng giá.|두 가지 방법이 있어요. 하나는 금요일에 물건이 들어올 때까지 기다리시는 거예요. 다른 하나는 값이 같은 다른 디자인으로 바꾸시는 거예요.
A|Thứ sáu em đi Đà Nẵng rồi. Có mẫu nào giống giống hông chị?|금요일에는 제가 다낭에 가요. 비슷한 디자인이 있어요?
B|Có cái áo sọc này, vải mỏng hơn, mặc mát. Em vô thử đi.|이 줄무늬 옷이 있어요. 천이 더 얇아서 입으면 시원해요. 들어가서 입어 보세요.
A|Dạ... Chị ơi, cái này vừa nè. Mà em mặc sọc ngang nhìn có mập hông?|네... 저기요, 이건 맞아요. 그런데 제가 가로줄 무늬를 입으면 뚱뚱해 보여요?
B|Hổng có đâu, nhìn gọn lắm. Chị đảm bảo, hổng đẹp em đem lại chị đổi tiếp.|전혀요, 아주 날씬해 보여요. 제가 보장해요. 안 예쁘면 다시 가져오세요, 또 바꿔 드릴게요.
A|Thôi, đổi một lần là em ngại lắm rồi. Em lấy cái này.|아니에요, 한 번 바꾸는 것도 아주 죄송해요. 이걸로 할게요.
B|Dạ. Cửa hàng chị thực hiện đổi hàng trong bảy ngày, em cứ thoải mái.|네. 우리 가게는 7일 안에는 교환해 드리니까 마음 편히 오세요.
A|Dạ em cảm ơn chị. Mà sao hôm qua em mặc cỡ vừa ở đây thì đâu có chật ta?|감사합니다. 그런데 어제 여기서 중간 치수를 입었을 때는 왜 안 꼈을까요?
B|Chắc tại hôm qua em thử áo lúc chưa ăn tối đó em. Lần sau ăn no rồi hãy đi mua đồ nha!|아마 어제는 저녁을 먹기 전에 입어 보셔서 그럴 거예요. 다음에는 배부르게 먹고 나서 옷을 사러 오세요!""",
'shop_06': """A|Chị ơi, hình như ly này hổng phải của em. Em kêu trà đào mà.|저기요, 이 잔은 제 것이 아닌 것 같아요. 저는 복숭아 차를 시켰는데요.
B|Ủa vậy hả em? Để chị coi lại. Ly này là nước sâm thảo mộc.|어, 그래요? 다시 확인해 볼게요. 이 잔은 약초 허브차예요.
A|Dạ, em uống một ngụm mới biết. Vị lạ lắm, đăng đắng.|네, 한 모금 마시고 나서야 알았어요. 맛이 아주 낯설고 쌉쌀해요.
B|Chị xin lỗi em nha. Vừa rồi có hai đơn ra cùng lúc, chắc bạn phục vụ đem lộn bàn.|죄송해요. 방금 주문 두 개가 한꺼번에 나와서 서빙하는 친구가 테이블을 헷갈렸나 봐요.
A|Dạ hổng sao. Vậy ly trà đào của em đang ở đâu chị?|괜찮아요. 그럼 제 복숭아 차는 지금 어디에 있어요?
B|Đáng lẽ nó ở bàn số năm. Chờ chị chút... Thì ra bàn số năm uống gần hết rồi em.|원래는 5번 테이블에 있어야 해요. 잠깐만요... 알고 보니 5번 테이블에서 거의 다 마셨네요.
A|Trời. Người ta hổng thấy lạ hả chị?|세상에. 그분은 이상하다고 안 느끼셨대요?
B|Chú đó nói «nước sâm bữa nay ngọt ghê, ngon hơn mọi bữa».|그 아저씨가 «오늘 약초차는 엄청 달아서 여느 때보다 맛있네»라고 하셨어요.
A|Tội nghiệp chú. Thôi vậy cũng vui. Chị làm ơn làm lại cho em ly trà đào nha.|아저씨가 안됐네요. 그래도 재미있어요. 복숭아 차를 다시 한 잔 만들어 주세요.
B|Dạ, chị làm liền. Ly này quán mời, em khỏi trả tiền.|네, 바로 만들게요. 이 잔은 가게에서 대접할 테니까 돈은 안 내셔도 돼요.
A|Thôi chị, lỗi nhỏ mà. Em trả tiền bình thường.|아니에요, 작은 실수잖아요. 평소대로 낼게요.
B|Đâu được. Khách tới quán là để thoải mái, chị để em chờ là chị áy náy lắm.|그럴 수 없어요. 손님은 편하게 쉬려고 오시는데 기다리시게 했으니까 제가 마음이 아주 불편해요.
A|Vậy em cảm ơn chị. Mà ly nước sâm này em uống tiếp được hông? Uống riết thấy cũng ngon.|그럼 감사합니다. 그런데 이 약초차는 제가 계속 마셔도 돼요? 자꾸 마시다 보니까 맛있어요.
B|Được chứ. Uống mát lắm đó em. Mai mốt em trở lại, chị pha cho ly ít đắng hơn.|그럼요. 마시면 몸이 아주 시원해져요. 다음에 다시 오시면 덜 쓰게 타 드릴게요.
A|Dạ. Quán mình dễ thương ghê, lộn nước mà em được uống hai ly.|네. 이 가게는 정말 정겹네요. 음료가 바뀌었는데 저는 두 잔을 마시게 됐어요.
B|Hân hạnh được phục vụ em. Mà em nói nhỏ thôi, chú bàn số năm nghe được lại đòi ly thứ hai bây giờ!|모시게 되어서 기뻐요. 그런데 작게 말씀하세요. 5번 테이블 아저씨가 들으면 지금 두 번째 잔을 달라고 하실 거예요!""",
'shop_07': """B|Đói quá. Tối nay tui làm biếng nấu, mình đặt đồ ăn đi.|너무 배고파. 오늘 저녁은 요리하기 귀찮으니까 우리 배달시키자.
A|Được. Bạn muốn ăn gì? Tui mở ứng dụng rồi nè.|좋아. 뭐 먹고 싶어? 나 앱을 켰어.
B|Có quán bún quậy mới mở gần đây. Món này gốc ở Phú Quốc, tui thèm lâu rồi.|이 근처에 분꿔이 가게가 새로 생겼어. 이 음식은 푸꾸옥에서 온 건데 오래전부터 먹고 싶었어.
A|Bún quậy là sao? Tên nghe ngộ vậy.|분꿔이가 뭐야? 이름이 재미있게 들리네.
B|Tại ăn là phải tự quậy nước chấm. Mà đặt về nhà thì chắc quán quậy sẵn cho mình.|먹을 때 찍어 먹는 소스를 직접 저어야 해서 그래. 그런데 집으로 시키면 아마 가게에서 미리 저어 줄 거야.
A|Rồi, hai tô. Ủa, có mã giảm năm mươi phần trăm cho đơn đầu tiên nè.|알았어, 두 그릇. 어, 첫 주문은 50퍼센트 깎아 주는 할인 코드가 있네.
B|Kèo thơm vậy! Nhập lẹ đi. Giao tầm bao lâu?|이렇게 좋은 조건이! 빨리 입력해. 배달은 얼마쯤 걸려?
A|Giao thường thì bốn mươi phút. Giao siêu tốc thì mười lăm phút, mà thêm mười ngàn.|일반 배달은 40분이야. 초고속 배달은 15분인데 만 동을 더 내야 해.
B|Siêu tốc đi. Bụng tui kêu nãy giờ rồi.|초고속으로 해. 아까부터 배에서 소리가 나.
A|Đặt rồi. Mà hẻm nhà mình khó tìm, lần nào anh giao hàng cũng lạc.|주문했어. 그런데 우리 집 골목은 찾기 어려워서 배달 기사님이 번번이 길을 잃어.
B|Thì bạn ghi chú vô: «Nhà cổng xanh, kế tiệm tạp hóa». Có gì người ta liên lạc.|그럼 메모에 «파란 대문 집, 구멍가게 옆»이라고 적어. 무슨 일이 있으면 연락이 올 거야.
A|Ghi rồi. Ủa, người ta gọi nè. Alo? Dạ, anh đang ở đâu?|적었어. 어, 전화가 왔네. 여보세요? 네, 지금 어디 계세요?
B|Sao rồi? Tới chưa?|어떻게 됐어? 도착했어?
A|Ảnh nói ảnh đứng trước cổng xanh mà hổng thấy ai. Mà mình có nghe tiếng xe đâu.|파란 대문 앞에 서 있는데 아무도 안 보인대. 그런데 우리는 오토바이 소리를 못 들었잖아.
B|Chết, hẻm kế bên cũng có một nhà cổng xanh. Chạy qua lẹ đi, bún nguội bây giờ!|큰일이다, 옆 골목에도 파란 대문 집이 하나 있어. 빨리 뛰어가, 국수 식겠어!
A|Rồi rồi. Chuyện ăn uống ở nhà này lần nào cũng phải chạy bộ mới có ăn!|알았어, 알았어. 이 집에서는 뭘 먹으려면 번번이 달리기를 해야 한다니까!""",
'shop_08': """A|Em ơi, tính tiền giùm {anh}. Một chai nước, một ổ bánh mì với hộp sữa chua.|저기요, 계산해 주세요. 물 한 병, 빵 하나, 그리고 요구르트 한 통이에요.
B|Dạ. {Anh} có muốn hâm nóng bánh mì hông?|네. 빵을 데워 드릴까요?
A|Có, hâm giùm {anh}. Mà sữa chua này lấy ở tủ lạnh ngoài cùng, còn hạn hông em?|네, 데워 주세요. 그런데 이 요구르트는 맨 바깥쪽 냉장고에서 꺼냈는데 유통 기한이 남았어요?
B|Dạ còn tới tuần sau. Tổng cộng bốn mươi hai ngàn. {Anh} có thẻ thành viên chưa?|다음 주까지 남았어요. 모두 4만 2천 동이에요. 회원 카드는 있으세요?
A|Chưa. Làm thẻ có lợi gì hông em?|아직 없어요. 카드를 만들면 무슨 좋은 점이 있어요?
B|Dạ mua đủ hai trăm ngàn thì được tặng một ly cà phê. Bất cứ cửa hàng nào trong thành phố cũng dùng được.|20만 동어치를 사시면 커피 한 잔을 드려요. 시내에 있는 어느 가게에서든 쓰실 수 있어요.
A|Vậy làm đi. Ngày nào {anh} cũng ghé đây mà.|그럼 만들어 주세요. 저는 날마다 여기 들르니까요.
B|Dạ {anh} đọc số điện thoại giùm em. Xong rồi. {Anh} cần bịch hông?|전화번호를 불러 주세요. 다 됐어요. 봉지가 필요하세요?
A|Khỏi, {anh} có túi vải. Bỏ bịch ni lông chỉ thêm rác thôi.|괜찮아요, 천 가방이 있어요. 비닐봉지에 담으면 쓰레기만 늘어요.
B|{Anh} hay ghê. Mà {anh} ơi, tờ năm trăm này em hổng đủ tiền thối. {Anh} có tiền nhỏ hơn hông?|멋지세요. 그런데 이 50만 동짜리는 거스름돈이 모자라요. 더 작은 돈이 있으세요?
A|Để coi... {anh} chỉ có tờ đó thôi. Hay {anh} mua thêm gì cho chẵn?|어디 보자... 그것밖에 없어요. 아니면 뭘 더 사서 거스름돈을 맞출까요?
B|Dạ {anh} quét mã này trả bằng điện thoại cũng được, mau lắm.|이 코드를 찍어서 휴대폰으로 내셔도 돼요. 아주 빨라요.
A|À ha, quên mất. Rồi, trả xong. Mà em ơi, ở đây có chỗ ngồi ăn hông?|아, 맞다, 깜빡했어요. 자, 냈어요. 그런데 여기 앉아서 먹을 자리가 있어요?
B|Dạ có, phía sau mấy thùng nước. Ăn xong {anh} bỏ vỏ vô thùng rác giùm em, bàn mới lau sạch sẽ đó.|네, 음료 상자들 뒤쪽에 있어요. 다 드시면 껍질은 쓰레기통에 넣어 주세요. 탁자를 방금 깨끗이 닦았어요.
A|Biết rồi. Ủa, cái hộp sữa chua này sao nhẹ quá vậy? Bên trong đâu có chứa gì.|알겠어요. 어, 이 요구르트 통은 왜 이렇게 가벼워요? 안에 아무것도 안 들었는데요.
B|Chết, đó là hộp mẫu để trưng bày. Em đổi hộp thiệt cho {anh} liền, may mà {anh} chưa cắm muỗng vô!|큰일이네요, 그건 진열해 두는 견본 통이에요. 바로 진짜로 바꿔 드릴게요. 숟가락을 꽂기 전이라 다행이에요!""",
})
