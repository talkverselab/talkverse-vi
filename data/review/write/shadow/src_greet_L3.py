"""새 프롬프트 형식 L3 회화 — 주제 「인사·만남」 6편. Claude 가 씀(2026-12-03). 한 줄 두세 문장까지, 16줄.
어른과는 chú·cô–con, 또래와는 tui·bạn. 남녀 같음."""
EP = {
'greet_01': ['hỏi thăm', 'ông bà', 'xung quanh', 'thoải mái', 'làm ơn', 'thông cảm', 'dơ', 'dẹp'],
'greet_03': ['thành viên', 'hoạt động', 'tổ chức', 'tự do', 'thể hiện', 'tính cách', 'bạn bè', 'khả năng'],
'greet_04': ['thuyền', 'đảo', 'chặng', 'di chuyển', 'khắp nơi', 'tưởng tượng', 'ngày xưa', 'câu chuyện'],
'greet_06': ['năng lượng', 'tinh thần', 'tác dụng', 'ho', 'khám', 'điều trị', 'lâu lâu', 'đàng hoàng'],
'greet_07': ['buôn bán', 'cha mẹ', 'giàu', 'nghèo', 'sạch', 'giá trị', 'ước mơ', 'công nhận'],
'greet_09': ['sử dụng', 'gừng', 'cháo', 'bột', 'chai', 'hợp lý', 'giải thích', 'tệ'],
}
T = {
'greet_01': """B|Chào con. Con mới dọn tới phòng số ba hả?|안녕. 3호실에 새로 이사 왔니?
A|Dạ, con mới tới hôm qua. Con chào cô, con tên là {name}.|네, 어제 왔어요. 안녕하세요, 저는 {name}라고 해요.
B|Cô ở phòng kế bên. Có gì cần thì cứ qua gõ cửa, đừng ngại nha.|나는 옆방에 살아. 필요한 게 있으면 건너와서 문을 두드려, 어려워하지 말고.
A|Dạ con cảm ơn cô. Con muốn hỏi thăm một chút, xung quanh đây có chợ hông cô?|감사합니다. 하나 여쭤보고 싶은데, 이 근처에 시장이 있어요?
B|Có, đi bộ năm phút là tới. Sáng sớm đồ tươi lắm, trưa là dẹp hết.|있지, 걸어서 5분이면 가. 이른 아침에는 물건이 아주 싱싱한데 점심때면 다 걷어 가.
A|Dạ. Mà cô ơi, tối qua con dọn đồ hơi ồn, cô thông cảm cho con nha.|네. 그런데 어젯밤에 제가 짐을 옮기느라 좀 시끄러웠는데 이해해 주세요.
B|Có sao đâu. Ở đây ai cũng thoải mái hết, chỉ có ông bà ở phòng một là ngủ sớm thôi.|괜찮아. 여기 사람들은 다 편하게 지내. 1호실 할아버지 할머니만 일찍 주무셔.
A|Vậy sau chín giờ con sẽ đi nhẹ nhẹ.|그럼 9시가 넘으면 살살 걸어 다닐게요.
B|Ngoan quá. Mà con ở một mình hả? Có biết nấu ăn hông?|착하기도 해라. 그런데 혼자 사니? 요리는 할 줄 알아?
A|Dạ con biết nấu mì gói thôi.|라면만 끓일 줄 알아요.
B|Trời đất, ăn vậy sao có sức. Chiều nay cô nấu canh chua, cô đem qua cho một tô.|세상에, 그렇게 먹고 어떻게 힘이 나. 오늘 저녁에 내가 깐쭈어를 끓이니까 한 그릇 가져다줄게.
A|Dạ thôi, con ngại lắm cô ơi.|아니에요, 너무 죄송해요.
B|Ngại gì, hàng xóm mà. Con chỉ cần làm ơn rửa tô sạch rồi trả cô là được.|죄송하긴, 이웃인데. 그릇만 깨끗이 씻어서 돌려주면 돼.
A|Dạ, con sẽ rửa thiệt sạch. À, cái hành lang hơi dơ, để con quét luôn cho.|네, 아주 깨끗이 씻을게요. 아, 복도가 좀 지저분한데 제가 쓸게요.
B|Thôi khỏi, cái đó tới lượt phòng hai quét. Ở đây chia lượt đàng hoàng lắm.|됐어, 그건 2호실이 쓸 차례야. 여기는 순서를 제대로 나눠서 해.
A|Vậy lượt của con là ngày nào cô? Con mới tới một ngày mà thấy như ở nhà rồi!|그럼 제 차례는 무슨 요일이에요? 온 지 하루밖에 안 됐는데 벌써 집 같아요!""",
'greet_03': """B|Chào bạn! Bạn tới nhóm trao đổi ngôn ngữ lần đầu hả?|안녕! 언어 교환 모임에는 처음 왔어?
A|Ừ, lần đầu. Tui hơi hồi hộp, hổng biết ở đây hoạt động sao.|응, 처음이야. 좀 떨려. 여기서는 어떻게 하는지 모르겠어.
B|Dễ lắm. Nửa tiếng đầu nói tiếng Việt, nửa tiếng sau nói tiếng Anh.|아주 쉬워. 처음 30분은 베트남어로 말하고 나중 30분은 영어로 말해.
A|Vậy nửa tiếng đầu chắc tui chỉ ngồi cười thôi.|그럼 처음 30분 동안 나는 앉아서 웃기만 하겠네.
B|Đâu có, bạn nói nãy giờ rõ lắm mà. Bạn học lâu chưa?|아니야, 아까부터 아주 또렷하게 말하던데. 배운 지 오래됐어?
A|Mới ba tháng. Tui nghe thì được, mà nói thì chưa thể hiện được hết ý.|이제 석 달 됐어. 듣는 건 되는데 말할 때는 생각을 다 나타내지 못해.
B|Ba tháng mà vầy là có khả năng lắm đó. Tui học tiếng Anh ba năm rồi vẫn run.|석 달에 이 정도면 소질이 대단한 거야. 나는 영어를 3년 배웠는데도 아직 떨려.
A|Vậy mình giúp nhau nha. Nhóm này có bao nhiêu thành viên?|그럼 우리 서로 돕자. 이 모임에는 회원이 몇 명이야?
B|Chừng ba chục. Mỗi tuần tới một nửa, tại ai cũng bận.|서른 명쯤. 다들 바빠서 주마다 반쯤 와.
A|Ai tổ chức nhóm vậy?|모임은 누가 꾸려?
B|Một chị làm hướng dẫn viên. Chị đó vui tính lắm, tính cách giống bà chủ quán.|관광 안내원으로 일하는 언니야. 정말 유쾌한 사람인데 성격이 꼭 가게 여주인 같아.
A|Giống bà chủ quán là sao?|가게 여주인 같다는 게 무슨 뜻이야?
B|Là gặp ai cũng hỏi «ăn cơm chưa». Lát nữa chị ấy hỏi bạn cho coi.|누구를 만나든 «밥 먹었어?» 하고 묻는다는 뜻이야. 조금 있으면 너한테도 물을 거야.
A|Ha ha. Ở đây nói chuyện tự do hả, hay có chủ đề?|하하. 여기서는 자유롭게 이야기해, 아니면 주제가 있어?
B|Có chủ đề. Tuần này là «bạn bè». Bạn kể về một người bạn của bạn là được.|주제가 있어. 이번 주는 «친구»야. 네 친구 한 명에 대해 이야기하면 돼.
A|Vậy dễ rồi. Tui sẽ kể về người bạn Việt Nam đầu tiên của tui — là bạn đó!|그럼 쉽네. 내 첫 베트남 친구에 대해 이야기할게. 바로 너야!""",
'greet_04': """B|Chỗ này có ai ngồi chưa bạn?|이 자리에 누가 앉았어요?
A|Chưa có ai. Bạn ngồi đi. Bạn cũng đi tour đảo hả?|아무도 없어요. 앉으세요. 섬 투어에 가세요?
B|Ừ. Tui đi lần thứ hai rồi, lần trước mưa nên chưa ra tới đảo.|네. 저는 두 번째예요. 지난번에는 비가 와서 섬까지 못 갔어요.
A|Vậy hả? Hôm nay trời đẹp, chắc là đi được.|그래요? 오늘은 날씨가 좋으니까 갈 수 있겠네요.
B|Mong vậy. Mà bạn là khách nước ngoài hả? Nói tiếng Việt giỏi ghê.|그러면 좋겠어요. 그런데 외국에서 오셨어요? 베트남어를 정말 잘하시네요.
A|Tui đang ở Sài Gòn mấy tháng. Cuối tuần là tui tranh thủ đi khắp nơi.|사이공에서 몇 달째 지내고 있어요. 주말이면 짬을 내서 여기저기 다녀요.
B|Sướng vậy. Tui là người ở đây mà còn chưa đi được nhiều bằng bạn.|좋겠어요. 저는 여기 사람인데도 당신만큼 많이 다니지 못했어요.
A|Chặng này đi xe bao lâu rồi mới xuống thuyền vậy?|이 구간은 버스로 얼마나 가야 배로 갈아타요?
B|Chừng hai tiếng xe, rồi di chuyển bằng thuyền thêm bốn mươi phút.|버스로 두 시간쯤 가고, 다시 배로 40분을 더 가요.
A|Tui chưa đi thuyền ở Việt Nam lần nào. Có lắc lắm hông?|저는 베트남에서 배를 타 본 적이 없어요. 많이 흔들려요?
B|Lắc chút xíu thôi. Bạn cứ tưởng tượng mình đang nằm võng là được.|조금만 흔들려요. 해먹에 누워 있다고 상상하면 돼요.
A|Nghe dễ chịu ha. Mà trên đảo có gì đặc biệt?|듣기에는 편안하네요. 그런데 섬에는 뭐가 특별해요?
B|Có một cái giếng cổ. Người ta kể ngày xưa có một cô gái ngồi đó chờ người yêu đi biển.|오래된 우물이 있어요. 옛날에 한 아가씨가 거기 앉아서 바다에 나간 연인을 기다렸다고 해요.
A|Rồi người đó có về hông?|그래서 그 사람은 돌아왔어요?
B|Câu chuyện đó có hai kiểu kết. Lát nữa hướng dẫn viên kể, bạn nghe thử kiểu nào.|그 이야기는 결말이 두 가지예요. 조금 있다가 안내원이 이야기하니까 어느 쪽인지 들어 보세요.
A|Vậy nếu hướng dẫn viên kể kết buồn thì bạn kể tui nghe kết vui nha!|그럼 안내원이 슬픈 결말을 이야기하면 저한테 행복한 결말을 들려주세요!""",
'greet_06': """B|Chào con. Sáng nào chú cũng thấy con chạy ngang đây.|안녕. 아침마다 네가 여기를 뛰어서 지나가는 걸 봐.
A|Dạ con chào chú. Sáng nào con cũng thấy chú tập, mà hổng dám làm phiền.|안녕하세요. 저도 아침마다 운동하시는 걸 봤는데 방해가 될까 봐 말을 못 걸었어요.
B|Phiền gì đâu. Chú tập dưỡng sinh ba chục năm rồi, có người hỏi là chú vui.|방해는 무슨. 나는 기 체조를 30년째 하고 있어서 누가 물어봐 주면 기뻐.
A|Ba chục năm lận hả chú? Hèn chi chú nhiều năng lượng ghê.|30년이나요? 어쩐지 기운이 넘치시더라고요.
B|Hồi trẻ chú yếu lắm, ho hoài, đi khám hoài mà hổng hết.|젊을 때는 몸이 아주 약했어. 계속 기침을 하고 계속 진찰을 받아도 낫지 않았어.
A|Rồi sao chú hết vậy?|그런데 어떻게 나으셨어요?
B|Bác sĩ nói điều trị là một chuyện, mình phải tự tập nữa. Chú tập từ đó tới giờ.|의사가 치료는 치료고 스스로 운동도 해야 한다고 했어. 그때부터 지금까지 하고 있어.
A|Tập vầy có tác dụng gì nhiều nhất hả chú?|이렇게 운동하면 뭐가 제일 좋아져요?
B|Ngủ ngon, ăn ngon, tinh thần nhẹ. Già rồi mà chú ít khi bệnh lắm.|잘 자고 잘 먹고 마음이 가벼워져. 나이가 들었는데도 나는 좀처럼 아프지 않아.
A|Con thì chạy được mười phút là thở hổng nổi.|저는 10분만 뛰어도 숨을 못 쉬겠어요.
B|Tại con chạy lẹ quá. Con thử tập với chú, chậm mà chắc.|네가 너무 빨리 뛰어서 그래. 나랑 같이 해 봐, 느려도 확실해.
A|Dạ được hả chú? Con hổng biết động tác nào hết.|그래도 돼요? 저는 동작을 하나도 몰라요.
B|Cứ nhìn chú rồi làm theo. Đứng cho đàng hoàng, thở chậm thôi.|나를 보고 따라 하면 돼. 똑바로 서서 천천히 숨을 쉬어.
A|Vầy hả chú? Ủa, sao mới giơ tay mà con mỏi rồi?|이렇게요? 어, 왜 팔만 들었는데 벌써 힘들죠?
B|Ha ha, lâu lâu mới tập thì vậy đó. Mai con ra sớm, chú chỉ từ đầu.|하하, 어쩌다 한 번 하면 그래. 내일 일찍 나와, 처음부터 가르쳐 줄게.
A|Dạ. Con chạy được năm cây mà thua chú cái giơ tay, mai con phải tới thiệt!|네. 5킬로미터를 뛰는 제가 팔 드는 것 하나로 졌으니 내일은 꼭 와야겠어요!""",
'greet_07': """B|Con tới rồi hả? Bữa nay vẫn một ổ thịt, hổng ớt, nhiều rau phải hông?|왔구나? 오늘도 고기 반미 하나에 고추는 빼고 채소는 많이, 맞지?
A|Dạ đúng rồi cô. Cô nhớ hết luôn, con cảm động ghê.|네, 맞아요. 다 기억하시네요. 정말 감동이에요.
B|Khách quen mà. Cô buôn bán ở góc này hai chục năm rồi, mặt ai cô cũng nhớ.|단골이잖아. 나는 이 모퉁이에서 20년째 장사하고 있어서 누구 얼굴이든 다 기억해.
A|Hai chục năm lận hả cô? Hồi đó cô bắt đầu bán sao vậy?|20년이나요? 그때는 어떻게 장사를 시작하셨어요?
B|Hồi đó nhà cô nghèo lắm. Cha mẹ cô cho cô cái xe đẩy, vậy là đi bán.|그때는 우리 집이 아주 가난했어. 부모님이 손수레를 하나 주셔서 그걸로 팔러 나갔지.
A|Rồi cô bán một mình tới giờ luôn hả?|그러고는 지금까지 혼자 팔아 오신 거예요?
B|Ừ. Nhờ cái xe này mà cô nuôi hai đứa con học xong đại học đó.|응. 이 수레 덕분에 아이 둘을 대학까지 다 가르쳤어.
A|Con công nhận cô giỏi thiệt. Bánh mì của cô ngon nhất khu này.|정말 대단하세요. 이 동네에서 여기 반미가 제일 맛있어요.
B|Ngon là tại cô làm sạch, đồ tươi. Lời ít mà khách tin, cái đó mới có giá trị.|맛있는 건 깨끗하게 만들고 재료가 싱싱해서야. 이익은 적어도 손님이 믿어 주니까 그게 정말 값진 거지.
A|Vậy giờ con của cô làm gì rồi cô?|그럼 지금 자녀분들은 무슨 일을 해요?
B|Một đứa làm ngân hàng, một đứa làm bác sĩ. Tụi nó kêu cô nghỉ mà cô hổng chịu.|한 명은 은행에 다니고 한 명은 의사야. 애들은 나더러 쉬라고 하는데 내가 싫다고 해.
A|Sao cô hổng nghỉ cho khỏe?|왜 편하게 쉬지 않으세요?
B|Nghỉ thì buồn lắm. Cô đâu có mơ giàu, cô chỉ thích sáng sáng gặp khách thôi.|쉬면 너무 심심해. 부자가 되기를 바라는 게 아니라 아침마다 손님을 만나는 게 좋을 뿐이야.
A|Vậy ước mơ của cô bây giờ là gì?|그럼 지금 꿈은 뭐예요?
B|Là con ăn hết ổ này rồi mai lại tới. Nè, cô cho thêm miếng chả.|네가 이걸 다 먹고 내일 또 오는 거야. 자, 어묵 한 조각을 더 넣어 줄게.
A|Dạ con cảm ơn cô. Vậy thì ước mơ của cô ngày nào cũng thành sự thật rồi!|감사합니다. 그럼 그 꿈은 날마다 이루어지고 있네요!""",
'greet_09': """B|Chào bạn. Bạn sử dụng bếp xong chưa? Tui chờ được, cứ từ từ.|안녕. 가스레인지 다 썼어? 나는 기다릴 수 있으니까 천천히 해.
A|Sắp xong rồi. Tui đang nấu cháo, mà hổng hiểu sao nó cứ lỏng như nước.|거의 다 됐어. 죽을 끓이고 있는데 왜 그런지 계속 물처럼 묽어.
B|Cho tui coi. À, bạn cho nhiều nước quá. Nấu thêm chút cho nó đặc lại là được.|어디 봐. 아, 물을 너무 많이 넣었네. 좀 더 끓여서 걸쭉해지게 하면 돼.
A|Vậy hả? Tui bị cảm nên muốn ăn cái gì nhẹ nhẹ.|그래? 감기에 걸려서 뭔가 가벼운 걸 먹고 싶었거든.
B|Bị cảm thì phải cho gừng vô. Tui có nè, để tui cắt cho.|감기에 걸렸으면 생강을 넣어야지. 나한테 있어, 내가 썰어 줄게.
A|Cảm ơn bạn nhiều. Bạn rành nấu ăn ghê.|정말 고마워. 요리를 아주 잘 아네.
B|Ở nhà tui phụ má nấu hoài. Mà cái chai gì đây? Bạn tính cho vô cháo hả?|집에서 늘 엄마를 도와 요리했어. 그런데 이 병은 뭐야? 죽에 넣으려던 거야?
A|Nước tương đó. Tui tưởng cho vô là thơm.|간장이야. 넣으면 향이 좋아질 줄 알았어.
B|Cho nước mắm mới hợp lý. Mà một chút thôi nha, đừng đổ cả chai.|느억맘을 넣어야 맞지. 그런데 조금만 넣어, 병째로 붓지 말고.
A|Ha ha, tui nấu ăn tệ lắm. Còn bịch bột này thì sao?|하하, 나는 요리를 정말 못해. 그럼 이 가루 봉지는 어때?
B|Trời, đó là bột giặt của ai để quên đó! Đừng cho vô!|세상에, 그건 누가 두고 간 가루 세제야! 넣지 마!
A|Chết, may mà có bạn. Chữ trên bịch tui đọc chưa hiểu.|이런, 네가 있어서 다행이다. 봉지에 적힌 글자를 나는 아직 못 읽어.
B|Để tui giải thích: bịch có hình cái áo là để giặt, có hình cái chén là để ăn.|내가 설명해 줄게. 옷 그림이 있는 봉지는 빨래할 때 쓰고 그릇 그림이 있는 건 먹는 거야.
A|Dễ hiểu ghê. Cháo đặc rồi nè, bạn ăn chung với tui hông?|알기 쉽네. 죽이 걸쭉해졌어. 나랑 같이 먹을래?
B|Được hả? Tui cũng đang đói. Mà bạn tên gì vậy?|그래도 돼? 나도 배가 고프던 참이야. 그런데 이름이 뭐야?
A|Tui tên {name}. Nấu chung nồi cháo xong mới hỏi tên, ở đây vui thiệt!|나는 {name}야. 죽 한 냄비를 같이 끓이고 나서야 이름을 묻다니, 여기 정말 재미있다!""",
}

# ── 12-03 밤 2차: 남은 상황 4편(greet_02·05·08·10). Claude 가 씀. ──
EP.update({
'greet_02': ['thì ra', 'vừa mới', 'thường xuyên', 'nghệ sĩ', 'ấn tượng', 'màu sắc', 'không lẽ', 'hân hạnh'],
'greet_05': ['chùa', 'khu vực', 'lối', 'tầm', 'thân thiện', 'nhất là', 'mở cửa', 'lễ'],
'greet_08': ['ẩm thực', 'dụng cụ', 'sạch sẽ', 'mỏng', 'nhẹ nhàng', 'ví dụ', 'quậy', 'trở'],
'greet_10': ['kiến thức', 'tương lai', 'trở thành', 'luật sư', 'thực tế', 'tự tin', 'văn hóa', 'thậm chí'],
})
T.update({
'greet_02': """B|Ủa, hôm qua bạn cũng ngồi bàn này phải hông? Tui nhớ cái nón của bạn.|어, 어제도 이 자리에 앉아 계셨죠? 그 모자가 기억나요.
A|Đúng rồi. Thì ra bạn là người ngồi vẽ ở tầng trên hả?|맞아요. 알고 보니 위층에서 그림을 그리던 분이시군요?
B|Ừ, tui đó. Tui ghé đây thường xuyên lắm, gần như ngày nào cũng tới.|네, 저예요. 여기에 아주 자주 들러요. 거의 날마다 와요.
A|Bạn là nghệ sĩ hả? Hôm qua tui thấy bức tranh của bạn đẹp ghê.|화가세요? 어제 그리시던 그림이 정말 예쁘던데요.
B|Đâu có, tui vẽ cho vui thôi. Tui làm kế toán, chẳng liên quan gì tới nghệ thuật hết.|아니에요, 그냥 재미로 그려요. 저는 회계 일을 해서 예술하고는 아무 상관이 없어요.
A|Vậy mà vẽ đẹp vậy. Tui ấn tượng nhất là màu sắc, nhìn rất là vui mắt.|그런데도 그렇게 잘 그리시네요. 저는 색깔이 제일 인상 깊었어요. 보기에 아주 즐거워요.
B|Cảm ơn bạn. Bữa nay tui vừa mới vẽ xong một bức nữa nè, bạn coi thử.|고마워요. 오늘 방금 한 장을 더 그렸어요. 한번 보세요.
A|Ủa, người trong tranh đội cái nón giống tui quá. Không lẽ là tui?|어, 그림 속 사람이 쓴 모자가 제 것이랑 똑같네요. 설마 저예요?
B|Bị phát hiện rồi. Hôm qua bạn ngồi đọc sách, ánh sáng đẹp quá nên tui lén vẽ.|들켰네요. 어제 책을 읽고 계셨는데 빛이 너무 예뻐서 몰래 그렸어요.
A|Trời, lần đầu có người vẽ tui đó. Mà sao mũi tui to dữ vậy?|세상에, 누가 저를 그려 준 건 처음이에요. 그런데 제 코가 왜 이렇게 커요?
B|Tại tui vẽ chưa có tự tin, tay run nên nó to ra. Xin lỗi bạn nha.|아직 자신 있게 못 그려서요. 손이 떨려서 커졌어요. 미안해요.
A|Hổng sao, tui thích lắm. Bạn bán bức này cho tui được hông?|괜찮아요, 정말 마음에 들어요. 이 그림을 저한테 파실 수 있어요?
B|Bán gì, tui tặng bạn luôn. Coi như quà làm quen.|팔긴요, 그냥 드릴게요. 알게 된 기념 선물로 생각하세요.
A|Vậy để tui mời bạn ly cà phê. Tui tên {name}, rất hân hạnh được làm quen.|그럼 제가 커피 한 잔 살게요. 저는 {name}예요. 알게 되어서 정말 반가워요.
B|Tui tên Khánh. Mà mai bạn có tới nữa hông? Tui muốn vẽ lại cái mũi cho đàng hoàng.|저는 카인이에요. 그런데 내일도 오세요? 코를 제대로 다시 그리고 싶어요.
A|Tới chứ. Mà lần này bạn nhớ vẽ mũi tui nhỏ lại một nửa nha!|당연히 오죠. 그런데 이번에는 제 코를 꼭 절반으로 줄여서 그려 주세요!""",
'greet_05': """A|Chú ơi, cho con hỏi, chùa Bà đi lối nào vậy chú?|아저씨, 뭐 좀 여쭤볼게요. 바 사원은 어느 길로 가요?
B|Chùa Bà hả? Con đi thẳng tới con sông, quẹo trái, tầm năm phút là tới.|바 사원? 강이 나올 때까지 곧장 가서 왼쪽으로 돌면 5분쯤 뒤에 도착해.
A|Dạ con cảm ơn chú. Mà giờ này chùa mở cửa chưa chú?|감사합니다. 그런데 지금 사원이 문을 열었어요?
B|Mở rồi. Bữa nay có lễ nên dân trong phường đi đông lắm.|열었어. 오늘은 행사가 있어서 동네 사람들이 아주 많이 가.
A|Lễ gì vậy chú? Con là khách du lịch, vô coi có được hông?|무슨 행사예요? 저는 여행객인데 들어가서 구경해도 돼요?
B|Được chứ. Ai vô cũng được, miễn là con ăn mặc gọn gàng, đừng nói lớn tiếng.|되고말고. 누구든지 들어가도 돼. 옷을 단정하게 입고 큰 소리로 말하지만 않으면 돼.
A|Dạ. Con thấy người ta cầm nhang đi vô. Con có cần mua hông chú?|네. 사람들이 향을 들고 들어가던데 저도 사야 해요?
B|Khỏi mua, trong chùa có sẵn. Con thắp một cây nhang, lạy Phật ba cái là được.|살 필요 없어, 사원 안에 준비돼 있어. 향을 하나 피우고 부처님께 세 번 절하면 돼.
A|Dạ. Khu vực này yên tĩnh ghê chú, khác hẳn trung tâm.|네. 이 동네는 정말 조용하네요. 시내하고는 아주 달라요.
B|Ừ, ở đây toàn nhà vườn. Người vùng này thân thiện lắm, nhất là mấy cô chú lớn tuổi.|응, 여기는 온통 마당 있는 집이야. 이 고장 사람들은 아주 친절해. 특히 나이 드신 어른들이 그래.
A|Dạ con thấy rồi. Con mới hỏi đường có một câu mà chú chỉ kỹ quá trời.|네, 알겠어요. 길을 한마디 여쭤봤을 뿐인데 정말 꼼꼼하게 알려 주시네요.
B|Thôi để chú dẫn con đi luôn. Chú cũng đang tính qua chùa.|그냥 내가 데려다줄게. 나도 사원에 가려던 참이야.
A|Thiệt hả chú? Con có làm phiền chú hông?|정말요? 제가 폐를 끼치는 거 아니에요?
B|Phiền gì. Nhà chú thờ Phật, tuần nào chú cũng qua đó quét sân.|폐는 무슨. 우리 집은 부처님을 모셔서 나는 매주 거기 가서 마당을 쓸어.
A|Vậy bữa nay con quét phụ chú nha. Coi như con trả ơn chỉ đường.|그럼 오늘은 제가 쓰는 걸 도울게요. 길을 알려 주신 은혜를 갚는 셈 치고요.
B|Được đó. Mà sân chùa rộng lắm nghe con, quét xong chắc con hết muốn hỏi đường ai luôn!|좋지. 그런데 사원 마당이 아주 넓어. 다 쓸고 나면 아마 다시는 누구한테도 길을 묻고 싶지 않을 거야!""",
'greet_08': """B|Chào bạn, mình chung một bếp nha. Bạn học lớp ẩm thực này lần đầu hả?|안녕, 우리 같은 조리대를 쓰네. 이 요리 수업은 처음이야?
A|Ừ, lần đầu. Tui nói trước nha, ở nhà tui chỉ biết nấu mì gói thôi.|응, 처음이야. 미리 말해 두는데 나는 집에서 라면밖에 끓일 줄 몰라.
B|Hổng sao, tui cũng vậy. Bữa nay học món gì ta?|괜찮아, 나도 그래. 오늘은 무슨 요리를 배우지?
A|Thịt heo kho với canh củ cải. Cô nói mình rửa dụng cụ cho sạch sẽ trước.|돼지고기 조림이랑 무국이야. 선생님이 먼저 조리 도구를 깨끗이 씻으라고 하셨어.
B|Để tui rửa. Bạn cắt củ cải đi, cắt mỏng thôi nha.|내가 씻을게. 너는 무를 썰어. 얇게 썰어야 해.
A|Mỏng cỡ nào? Ví dụ như vầy được chưa?|얼마나 얇게? 예를 들면 이 정도면 돼?
B|Trời, cái đó là cục gạch chứ mỏng gì. Bạn cắt nhẹ nhàng thôi, đừng chặt.|세상에, 그건 벽돌이지 뭐가 얇아. 살살 썰어, 내리치지 말고.
A|Rồi rồi. Còn bạn, sao đổ dầu nhiều dữ vậy?|알았어, 알았어. 그런데 너는 왜 그렇게 기름을 많이 부어?
B|Ủa, cô nói hai muỗng mà. Chết, tui lấy lộn cái muỗng múc canh.|어, 선생님이 두 숟갈이라고 하셨는데. 큰일 났다, 국자를 잘못 집었어.
A|Thôi kệ, bỏ thịt vô đi. Bạn quậy đều tay nha, tui lo nồi canh.|그냥 둬, 고기를 넣어. 네가 골고루 저어, 나는 국 냄비를 맡을게.
B|Bạn ơi, thịt bắt đầu bốc khói rồi. Giờ trở mặt hay để vậy?|저기, 고기에서 연기가 나기 시작했어. 지금 뒤집어, 아니면 그대로 둬?
A|Trở lẹ đi! Mà khoan, cô dặn là phải hầm lửa nhỏ mà.|빨리 뒤집어! 아, 잠깐만. 선생님이 약한 불로 푹 끓이라고 당부하셨잖아.
B|Lửa này là nhỏ nhất rồi đó. Hay tại tui chưa bỏ nước?|이게 제일 약한 불이야. 혹시 내가 물을 안 넣어서 그런가?
A|Trời đất, kho mà hổng có nước thì thành thịt nướng rồi còn gì.|세상에, 조림에 물이 없으면 구이가 된 거잖아.
B|Thì mình nói với cô là hai đứa nghĩ ra món mới. Thêm ít rau húng lên cho đẹp.|그럼 선생님께 우리 둘이 새 요리를 생각해 냈다고 하자. 보기 좋게 박하 잎을 조금 올리고.
A|Được. Món này tên là «heo kho khô», đảm bảo cả lớp chưa ai ăn bao giờ!|좋아. 이 요리 이름은 «물기 없는 돼지 조림»이야. 반에서 아무도 먹어 본 적이 없는 건 내가 보장해!""",
'greet_10': """B|Chào bạn! Xin lỗi, bạn nói tiếng Việt được hông?|안녕하세요! 죄송한데 베트남어 하실 수 있어요?
A|Được chút chút. Bạn cần gì hả?|조금 해요. 뭐 필요하신 게 있어요?
B|Tui là sinh viên, đang học tiếng Anh. Thầy dặn phải ra công viên tìm người nước ngoài để luyện nói.|저는 대학생이고 영어를 배우고 있어요. 선생님이 공원에 나가서 외국 사람을 찾아 말하기 연습을 하라고 당부하셨어요.
A|Vậy hả? Bạn học ngành gì?|그래요? 무슨 전공이에요?
B|Tui học luật. Tui muốn trở thành luật sư, trong tương lai làm cho công ty nước ngoài.|법을 공부해요. 변호사가 되어서 앞으로 외국 회사에서 일하고 싶어요.
A|Giỏi ghê. Vậy thì phải giỏi tiếng Anh rồi.|대단하네요. 그럼 영어를 잘해야겠네요.
B|Đúng rồi. Kiến thức trong sách thì tui có, mà thực tế gặp người nước ngoài là tui quên hết.|맞아요. 책에 있는 지식은 아는데 실제로 외국 사람을 만나면 다 잊어버려요.
A|Tui hiểu mà. Tui học tiếng Việt cũng vậy, thậm chí có bữa kêu ly cà phê cũng nói sai.|이해해요. 저도 베트남어를 배울 때 그래요. 심지어 커피 한 잔을 주문하다가 틀리게 말한 날도 있어요.
B|Mà bạn nói tự tin lắm. Bí quyết là gì vậy?|그런데 아주 자신 있게 말씀하시는데요. 비결이 뭐예요?
A|Thực ra tui sai hoài à. Nhưng tui nghĩ sai thì người ta sửa, có mất gì đâu.|사실은 저도 늘 틀려요. 그래도 틀리면 사람들이 고쳐 주니까 잃을 게 없다고 생각해요.
B|Nghe hay đó. Vậy mình nói tiếng Anh một vài phút được hông? Tui hỏi trước nha.|좋은 말이네요. 그럼 우리 몇 분만 영어로 말해도 돼요? 제가 먼저 물어볼게요.
A|Được. Mà hay là bạn nói tiếng Anh, tui trả lời tiếng Việt, hai đứa cùng luyện.|좋아요. 아니면 이렇게 해요. 영어로 말씀하시면 저는 베트남어로 대답할게요. 둘이 같이 연습하는 거예요.
B|Ý hay! Mà bạn tới từ đâu? Mỹ hả? Tui mê văn hóa Mỹ lắm.|좋은 생각이에요! 그런데 어디에서 오셨어요? 미국이에요? 저는 미국 문화를 정말 좋아해요.
A|Bí mật. Bạn đoán bằng tiếng Anh đi, đoán trúng tui mời nước mía.|비밀이에요. 영어로 맞혀 보세요. 맞히면 사탕수수 주스를 살게요.
B|Trời, vậy là tui phải nói tên hết các nước trên thế giới bằng tiếng Anh hả?|세상에, 그럼 제가 세상 모든 나라 이름을 영어로 말해야 해요?
A|Đúng rồi. Luật sư tương lai thì phải biết kiên nhẫn chứ!|맞아요. 미래의 변호사라면 참을성이 있어야죠!""",
})
