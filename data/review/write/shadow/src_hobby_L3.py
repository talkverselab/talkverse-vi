"""새 프롬프트 형식 L3 회화 — 주제 「흥미·취미」 7편. Claude 가 쓴 밑글(2026-12-03). 친구끼리는 tui·bạn, 가게 주인은 호칭 고정. 한 줄 두세 문장까지, 16줄."""
EP = {
'hobby_01': ['âm nhạc', 'sôi động', 'sến', 'ca sĩ', 'biểu diễn', 'cảm nhận', 'tâm trạng', 'lẫn'],
'hobby_02': ['đạo diễn', 'nạn nhân', 'hung thủ', 'manh mối', 'kết thúc', 'bất ngờ', 'theo dõi', 'coi chừng'],
'hobby_03': ['thành viên', 'hoạt động', 'tinh thần', 'năng lượng', 'đạt', 'vượt', 'chặng', 'trượt'],
'hobby_04': ['bánh xèo', 'bột', 'gừng', 'sử dụng', 'đảo', 'chính xác', 'tác dụng', 'tệ'],
'hobby_05': ['ánh sáng', 'thời điểm', 'mây', 'suối', 'di chuyển', 'tìm kiếm', 'xứng đáng', 'chạm'],
'hobby_08': ['đấu', 'giải thưởng', 'ngôi sao', 'chuyên nghiệp', 'thể hiện', 'phạt', 'hồi hộp', 'giây'],
'hobby_10': ['phiêu lưu', 'hang', 'thuyền', 'đảo', 'trèo', 'khắp nơi', 'tưởng tượng', 'tự do'],
}
T = {
'hobby_01': """B|Bạn đang nghe gì vậy? Tui thấy bạn gật gù nãy giờ.|뭘 듣고 있어? 아까부터 고개를 끄덕이고 있던데.
A|Nhạc Việt đó. Tui mới tìm được một ca sĩ hát hay lắm.|베트남 노래야. 노래를 정말 잘하는 가수를 방금 찾았어.
B|Cho tui nghe với. Ủa, bài này sến quá vậy?|나도 좀 들려줘. 어, 이 노래 왜 이렇게 구슬프고 촌스러워?
A|Sến là sao? Tui thấy âm nhạc kiểu này dễ nghe mà.|촌스럽다는 게 무슨 뜻이야? 나는 이런 음악이 듣기 편한데.
B|Sến là nhạc buồn buồn, toàn chuyện chia tay. Ông bà tui hay nghe lắm.|슬프고 온통 헤어지는 이야기뿐인 노래를 그렇게 불러. 우리 할아버지 할머니가 자주 들으셔.
A|Vậy hả? Tui đâu có hiểu hết lời, chỉ cảm nhận được là giọng ấm.|그래? 나는 가사를 다 알아듣지 못하고 목소리가 따뜻하다는 것만 느꼈어.
B|Thì cũng hay. Mà bạn thử nghe nhạc sôi động hơn đi, tui gửi cho vài bài.|그것도 좋지. 그런데 좀 더 신나는 음악도 들어 봐. 내가 몇 곡 보내 줄게.
A|Được. Bạn hay nghe nhạc lúc nào?|좋아. 너는 주로 언제 음악을 들어?
B|Lúc chạy xe. Tâm trạng vui thì nghe nhạc nhanh, buồn thì nghe nhạc chậm.|오토바이를 탈 때. 기분이 좋으면 빠른 노래를 듣고 우울하면 느린 노래를 들어.
A|Tui thì nghe lẫn lộn hết, miễn là giọng hay.|나는 이것저것 섞어서 다 들어. 목소리만 좋으면 돼.
B|Cuối tuần này có buổi biểu diễn ngoài trời ở phố đi bộ đó. Đi hông?|이번 주말에 보행자 거리에서 야외 공연이 있어. 갈래?
A|Đi chứ. Có ca sĩ nào nổi tiếng hông?|가야지. 유명한 가수가 나와?
B|Toàn mấy bạn sinh viên thôi, mà hát hay hổng thua ai đâu.|다 대학생들이야. 그래도 노래는 누구한테도 안 져.
A|Vậy càng thích. Mà họ có hát nhạc sến hông?|그럼 더 좋지. 그런데 구슬픈 옛 노래도 불러?
B|Chắc là hông. Bạn thích nhạc sến thiệt hả?|아마 안 부를걸. 너 정말 그런 노래를 좋아해?
A|Thích. Tui tính học thuộc một bài để hát tặng ông bà bạn!|좋아해. 한 곡을 외워서 너희 할아버지 할머니께 불러 드릴 생각이야!""",
'hobby_02': """B|Tối qua bạn coi tập mới chưa? Tui coi xong mà ngủ hổng được.|어젯밤에 새 회를 봤어? 나는 다 보고 나서 잠을 못 잤어.
A|Chưa. Đừng kể nha, tui đang theo dõi tới tập năm thôi.|아직. 말하지 마, 나는 이제 5회까지밖에 못 봤어.
B|Tập năm hả? Vậy là bạn chưa biết ai là hung thủ rồi.|5회? 그럼 누가 범인인지 아직 모르겠네.
A|Chưa. Tui đoán là ông chủ tiệm vàng, tại ổng có nhiều manh mối lạ lắm.|아직 몰라. 나는 금은방 주인이라고 짐작해. 그 사람한테 이상한 단서가 많거든.
B|Ha ha, ai mới coi cũng đoán vậy hết.|하하, 처음 보는 사람은 다 그렇게 짐작해.
A|Vậy là hổng phải hả? Khoan, đừng nói!|그럼 아니라는 거야? 잠깐, 말하지 마!
B|Tui đâu có nói gì. Tui chỉ nói là đạo diễn phim này giỏi gạt người coi lắm.|나는 아무 말도 안 했어. 이 드라마 감독이 보는 사람을 아주 잘 속인다고만 했어.
A|Còn nạn nhân thì sao? Tui thấy cô đó cũng có gì đó đáng nghi.|피해자는 어때? 나는 그 여자도 뭔가 수상해 보였어.
B|Bạn để ý kỹ ghê. Tới tập tám bạn sẽ thấy.|꼼꼼하게 봤네. 8회가 되면 알게 될 거야.
A|Thấy cái gì? Nói một chút thôi, đừng nói hết.|뭘 알게 돼? 조금만 말해 줘, 다 말하지는 말고.
B|Thôi, nói một chút là bạn giận tui liền.|관둘래. 조금만 말해도 너는 바로 나한테 화낼 거야.
A|Ừ ha. Vậy cuối tuần tui coi một lèo cho tới tập cuối.|그렇겠다. 그럼 주말에 마지막 회까지 한 번에 다 볼게.
B|Coi chừng thức trắng đêm đó. Phim này càng về sau càng bất ngờ.|밤을 꼬박 새울 수도 있으니까 조심해. 이 드라마는 뒤로 갈수록 반전이 많아.
A|Kết thúc có buồn hông? Tui sợ mấy phim kết buồn lắm.|결말이 슬퍼? 나는 슬프게 끝나는 드라마가 정말 싫어.
B|Hổng buồn, mà bạn sẽ muốn coi lại từ đầu.|슬프지는 않아. 그런데 처음부터 다시 보고 싶어질 거야.
A|Trời, vậy là ông chủ tiệm vàng vô tội thiệt rồi. Bạn vừa kể hết còn gì!|세상에, 그럼 금은방 주인은 정말 죄가 없는 거네. 네가 방금 다 말해 버렸잖아!""",
'hobby_03': """B|Chào bạn! Bạn là thành viên mới của nhóm chạy bộ hả?|안녕하세요! 달리기 모임에 새로 온 분이세요?
A|Dạ đúng rồi. Bữa nay là buổi đầu của tui, hơi hồi hộp.|네, 맞아요. 오늘이 저한테는 첫날이라 좀 떨려요.
B|Đừng lo. Nhóm mình hoạt động cho vui là chính, hổng ai ép ai hết.|걱정하지 마세요. 우리 모임은 즐겁게 하는 게 먼저라서 아무도 억지로 시키지 않아요.
A|Vậy bữa nay mình chạy bao xa?|그럼 오늘은 얼마나 뛰어요?
B|Năm cây số, chia làm hai chặng. Giữa đường có nghỉ uống nước.|5킬로미터를 두 구간으로 나눠서 뛰어요. 중간에 쉬면서 물을 마셔요.
A|Năm cây hả? Bình thường tui chạy được có hai cây là hết năng lượng.|5킬로미터요? 저는 평소에 2킬로미터만 뛰어도 기운이 다 빠져요.
B|Hổng sao. Mệt thì đi bộ, miễn là tới đích.|괜찮아요. 힘들면 걸어도 돼요. 끝까지 가기만 하면 돼요.
A|Mọi người ở đây chạy lâu chưa?|여기 분들은 달린 지 오래됐어요?
B|Có người mười năm, có người mới một tuần. Tinh thần là quan trọng nhất.|10년 된 사람도 있고 일주일 된 사람도 있어요. 마음가짐이 가장 중요해요.
A|Nghe vậy tui yên tâm rồi. Mà sáng sớm đường có trơn hông?|그 말을 들으니 마음이 놓여요. 그런데 이른 아침에는 길이 미끄럽지 않아요?
B|Hôm qua mưa nên hơi trơn. Bạn chạy chậm thôi, coi chừng trượt chân.|어제 비가 와서 좀 미끄러워요. 천천히 뛰세요, 발이 미끄러지지 않게 조심하고요.
A|Dạ. Vậy tui chạy sau cùng cho chắc.|네. 그럼 안전하게 맨 뒤에서 뛸게요.
B|Được. Tháng sau nhóm còn có giải chạy mười cây nữa, bạn thử đi.|좋아요. 다음 달에는 모임에서 10킬로미터 대회도 여는데 한번 나가 보세요.
A|Mười cây thì chắc tui chưa đạt nổi đâu.|10킬로미터는 아직 제가 해낼 수 없을 것 같아요.
B|Ai cũng nói vậy hết. Rồi một tháng sau là vượt qua hết.|다들 그렇게 말해요. 그러다가 한 달 뒤에는 다 해내요.
A|Vậy tui đặt mục tiêu nhỏ trước: bữa nay chạy xong mà còn sức ăn sáng!|그럼 저는 작은 목표부터 세울게요. 오늘 다 뛰고 나서도 아침 먹을 힘이 남아 있는 것!""",
'hobby_04': """B|Bữa nay tui chỉ bạn làm bánh xèo nha. Món này nhìn khó mà làm dễ lắm.|오늘은 반쌔오 만드는 법을 가르쳐 줄게. 이 음식은 어려워 보여도 만들기는 아주 쉬워.
A|Tui thích bánh xèo lắm. Mà bột này pha sao vậy?|나는 반쌔오를 정말 좋아해. 그런데 이 반죽은 어떻게 개는 거야?
B|Bột gạo với nước cốt dừa, thêm chút bột nghệ cho vàng.|쌀가루에 코코넛 밀크를 넣고, 노랗게 되라고 강황 가루를 조금 넣어.
A|Chính xác là bao nhiêu nước? Tui hay pha lỏng quá.|물은 정확히 얼마나 넣어? 나는 자주 너무 묽게 개거든.
B|Hổng cần chính xác đâu. Cứ pha tới khi nào bột chảy như sữa là được.|정확할 필요는 없어. 반죽이 우유처럼 흐를 때까지 개면 돼.
A|Vậy còn nước chấm? Tui thấy có gừng ở đây.|그럼 찍어 먹는 소스는? 여기 생강이 있네.
B|Gừng là để nấu chè chút nữa. Nước chấm thì sử dụng nước mắm, chanh, đường.|생강은 조금 있다가 째를 끓일 때 쓸 거야. 소스에는 느억맘, 라임, 설탕을 써.
A|Rồi, giờ đổ bột vô chảo hả?|알겠어. 이제 반죽을 팬에 부으면 돼?
B|Khoan, chảo phải thiệt nóng. Nghe tiếng «xèo» là đúng.|잠깐, 팬이 아주 뜨거워야 해. «쌔오» 소리가 나면 제대로 된 거야.
A|À, vì thế mà nó tên là bánh xèo hả?|아, 그래서 이름이 반쌔오구나?
B|Đúng rồi. Giờ bạn đảo chảo cho bột tráng đều ra.|맞아. 이제 팬을 돌려서 반죽이 고르게 퍼지게 해.
A|Vầy hả? Ủa, sao bánh của tui dày như cái nệm vậy?|이렇게? 어, 왜 내 반쌔오는 매트리스처럼 두껍지?
B|Tại bạn đổ nhiều bột quá. Hổng sao, cái đầu tiên của ai cũng tệ hết.|반죽을 너무 많이 부어서 그래. 괜찮아, 누구나 첫 장은 엉망이야.
A|Vậy cái này tui ăn, cái đẹp để dành chụp hình.|그럼 이건 내가 먹고 예쁜 건 사진 찍게 남겨 둘게.
B|Ăn với rau nhiều vô nha. Rau có tác dụng làm bớt ngán.|채소를 많이 곁들여 먹어. 채소가 느끼함을 덜어 줘.
A|Ngon quá! Dày như nệm mà ăn vẫn ngon, vậy là tui có khiếu rồi!|정말 맛있다! 매트리스처럼 두꺼운데도 맛있으니까 나는 소질이 있는 거네!""",
'hobby_05': """B|Bạn muốn chụp hình đẹp hả? Vậy phải dậy sớm, thời điểm đẹp nhất là lúc mặt trời mới lên.|예쁜 사진을 찍고 싶어? 그럼 일찍 일어나야 해. 가장 좋은 때는 해가 막 뜰 때야.
A|Mấy giờ lận? Tui dậy sớm dở lắm.|도대체 몇 시야? 나는 일찍 일어나는 걸 정말 못해.
B|Năm giờ. Lúc đó ánh sáng mềm, mây lại có màu hồng.|5시. 그때는 빛이 부드럽고 구름도 분홍빛이야.
A|Nghe hấp dẫn đó. Mà chụp ở đâu?|솔깃하네. 그런데 어디서 찍어?
B|Ngoài thành phố có một con suối nhỏ, ít người biết lắm.|도시 밖에 작은 개울이 하나 있는데 아는 사람이 거의 없어.
A|Xa hông? Di chuyển bằng gì?|멀어? 뭘 타고 가?
B|Chạy xe máy chừng một tiếng. Đường hơi xấu nhưng tới nơi là thấy xứng đáng liền.|오토바이로 한 시간쯤 걸려. 길은 좀 나쁘지만 도착하면 바로 올 만했다는 생각이 들어.
A|Bạn tìm kiếm mấy chỗ này ở đâu vậy?|이런 곳은 어디서 찾아?
B|Tui hỏi mấy chú xe ôm. Mấy chú biết hết, còn rành hơn trên mạng nữa.|오토바이 택시 아저씨들한테 물어봐. 아저씨들은 다 아셔. 인터넷보다 더 잘 아셔.
A|Hay ghê. Tới đó rồi tui nên chụp cái gì trước?|대단하다. 거기 가면 뭘 먼저 찍어야 해?
B|Chụp nước chảy qua đá. Bạn để máy thiệt thấp, gần chạm mặt nước luôn.|바위 위로 흐르는 물을 찍어. 카메라를 아주 낮게, 수면에 거의 닿을 만큼 내려.
A|Lỡ rớt điện thoại xuống suối thì sao?|휴대폰을 개울에 빠뜨리면 어떡해?
B|Thì có thêm một câu chuyện để kể. Tui rớt hai cái rồi đó.|그러면 들려줄 이야기가 하나 더 생기는 거지. 나는 벌써 두 대를 빠뜨렸어.
A|Trời, vậy mà bạn còn rủ tui đi.|세상에, 그런데도 나한테 가자고 하는 거야?
B|Tại hình đẹp lắm, mất hai cái điện thoại cũng đáng.|사진이 정말 예쁘거든. 휴대폰 두 대를 잃어도 아깝지 않아.
A|Vậy tui đi. Mà tui sẽ cột điện thoại vô tay cho chắc ăn!|그럼 갈게. 대신 나는 확실하게 휴대폰을 손에 묶고 갈 거야!""",
'hobby_08': """B|Lẹ lên bạn ơi, trận đấu sắp bắt đầu rồi! Tui giữ chỗ cho bạn nè.|빨리 와, 경기가 곧 시작해! 네 자리 맡아 놨어.
A|Tới rồi tới rồi. Bữa nay đội nào đá với đội nào vậy?|왔어 왔어. 오늘은 어느 팀이랑 어느 팀이 붙어?
B|Việt Nam đá với Thái Lan. Trận này mà thắng là được vô chung kết.|베트남이랑 태국이 붙어. 이 경기를 이기면 결승에 올라가.
A|Hèn chi quán đông dữ vậy. Ai là ngôi sao của đội mình?|어쩐지 가게가 엄청 붐비더라. 우리 팀에서는 누가 스타야?
B|Số mười đó. Ảnh đá chuyên nghiệp ở nước ngoài mấy năm rồi.|10번 선수야. 그 형은 외국에서 프로로 몇 년째 뛰고 있어.
A|Ồ, anh đó chạy lẹ ghê. Ủa, sao trọng tài thổi còi vậy?|오, 저 사람 정말 빠르다. 어, 심판이 왜 휘슬을 불어?
B|Phạt đền! Trời ơi, hồi hộp quá, tui hổng dám coi.|페널티킥이야! 아이고, 너무 떨려서 못 보겠어.
A|Bạn che mắt thì sao biết vô hay hổng vô?|눈을 가리면 들어갔는지 안 들어갔는지 어떻게 알아?
B|Thì nghe cả quán la là biết. … Vô rồi hả?|가게 사람들이 다 소리 지르는 걸 들으면 알아. … 들어갔어?
A|Vô rồi! Một không! Mọi người ôm nhau quá trời kìa.|들어갔어! 1 대 0! 저기 봐, 사람들이 서로 얼싸안고 난리야.
B|Đã quá! Bữa nay đội mình thể hiện hay hơn mấy trận trước nhiều.|속이 다 시원하다! 오늘 우리 팀은 지난 경기들보다 훨씬 잘하네.
A|Mà còn bao lâu nữa mới hết trận?|그런데 경기가 끝나려면 얼마나 남았어?
B|Còn ba mươi giây thôi. Giữ được là thắng.|30초밖에 안 남았어. 지키기만 하면 이겨.
A|Hai mươi giây… mười giây… Hết giờ rồi!|20초… 10초… 시간이 다 됐다!
B|Thắng rồi! Năm nay mà được giải thưởng là tui khao cả quán luôn!|이겼다! 올해 우승 상을 타면 내가 가게 사람들한테 다 쏠게!
A|Bạn nói lớn quá, cả quán quay lại nhìn bạn rồi kìa. Chắc bạn phải khao thiệt đó!|너무 크게 말했어. 저기 봐, 가게 사람들이 다 너를 돌아보잖아. 진짜로 쏴야겠다!""",
'hobby_10': """B|Nghe nói bạn mới đi Quảng Bình về hả? Kể tui nghe với.|꽝빈에 막 다녀왔다면서? 나한테도 이야기해 줘.
A|Ừ, một chuyến phiêu lưu thiệt sự luôn. Tui đi thuyền vô một cái hang lớn lắm.|응, 정말 제대로 된 모험이었어. 배를 타고 엄청나게 큰 동굴에 들어갔어.
B|Hang đó tối hông? Tui sợ chỗ tối lắm.|그 동굴은 어두워? 나는 어두운 데가 정말 무서워.
A|Tối thui. Chỉ có ánh đèn trên nón thôi, mà nhờ vậy mới thấy đá đẹp.|깜깜해. 모자에 달린 불빛밖에 없어. 그런데 그 덕분에 바위가 예쁘게 보여.
B|Rồi bạn có phải trèo gì hông?|그래서 어디를 기어오르기도 했어?
A|Có. Trèo qua mấy tảng đá trơn lắm, tui trượt hai lần.|응. 아주 미끄러운 바위 몇 개를 기어올랐는데 두 번이나 미끄러졌어.
B|Trời, có đau hông?|세상에, 아프지 않았어?
A|Hổng đau, chỉ mắc cỡ thôi, tại cả đoàn quay lại nhìn.|아프지는 않고 창피하기만 했어. 일행이 다 돌아봤거든.
B|Ha ha. Vậy trong hang có gì đặc biệt?|하하. 그럼 동굴 안에는 뭐가 특별했어?
A|Có một cái hồ nhỏ, nước trong tới mức tưởng tượng hổng nổi.|작은 호수가 하나 있는데 물이 상상도 못 할 만큼 맑아.
B|Bạn có bơi hông?|수영도 했어?
A|Có chứ. Nước lạnh mà bơi xong thấy tự do ghê.|당연하지. 물은 차가운데 수영하고 나니까 정말 자유로운 느낌이었어.
B|Nghe mà thèm. Tui đi khắp nơi rồi mà chưa tới đó lần nào.|듣기만 해도 부럽다. 나는 여기저기 다 다녔는데 거기는 한 번도 못 가 봤어.
A|Vậy lần sau mình đi chung. Tui còn muốn ra mấy cái đảo gần đó nữa.|그럼 다음에는 같이 가자. 나는 그 근처 섬들에도 가 보고 싶어.
B|Được. Mà bạn là khách du lịch, sao rành hơn tui vậy?|좋아. 그런데 너는 여행자인데 왜 나보다 더 잘 알아?
A|Tại tui hỏi đường nhiều quá. Giờ cả xóm ở đó ai cũng biết tên tui!|길을 너무 많이 물어봤거든. 이제 그 동네 사람들은 모두 내 이름을 알아!""",
}

# ── 12-03 밤 2차: 남은 상황 3편(hobby_06·07·09). Claude 가 씀. hobby_06 바리스타는 em, 손님은 {anh}. ──
EP.update({
'hobby_06': ['thường xuyên', 'luôn luôn', 'quá trình', 'ban đầu', 'cực kỳ', 'xuất sắc', 'tạm thời', 'phục vụ'],
'hobby_07': ['nhịp', 'trình diễn', 'sân khấu', 'nghệ sĩ', 'tự hào', 'kiểm soát', 'sự kiện', 'sức mạnh'],
'hobby_09': ['vườn', 'gốc', 'thường xuyên', 'phong thủy', 'độc', 'tán', 'sương', 'bụi'],
})
T.update({
'hobby_06': """B|Chào {anh}. Bữa nay vẫn cà phê sữa đá, ít ngọt như mọi khi hả?|어서 오세요. 오늘도 늘 드시던 대로 덜 달게 한 아이스 연유 커피죠?
A|Em nhớ hay ghê. Mà bữa nay {anh} muốn thử cái gì mới, em tư vấn đi.|기억력이 정말 좋네요. 그런데 오늘은 새로운 걸 마셔 보고 싶어요. 추천해 주세요.
B|Dạ. {Anh} thích vị đậm hay nhẹ nhàng?|네. 진한 맛이 좋으세요, 부드러운 맛이 좋으세요?
A|Ban đầu {anh} chỉ uống được loại nhẹ. Mà ghé đây thường xuyên quá nên giờ thích đậm rồi.|처음에는 연한 것만 마실 수 있었어요. 그런데 여기에 너무 자주 들르다 보니까 이제는 진한 게 좋아졌어요.
B|Vậy {anh} thử cà phê pha phin đi. Cực kỳ thơm, uống xong tỉnh tới chiều.|그럼 핀으로 내린 커피를 드셔 보세요. 향이 아주 진하고 마시고 나면 오후까지 정신이 말짱해요.
A|Nghe hấp dẫn. Mà pha phin thì chờ lâu hông em?|끌리네요. 그런데 핀으로 내리면 오래 기다려야 해요?
B|Dạ tầm năm phút. Quá trình nhỏ giọt chậm vậy mới ngon, {anh} ngồi coi cho vui.|5분쯤이요. 그렇게 천천히 방울방울 떨어져야 맛있어요. 앉아서 재미 삼아 구경하세요.
A|Được. Em làm ở đây lâu chưa mà rành quá vậy?|좋아요. 여기서 얼마나 오래 일했길래 그렇게 잘 알아요?
B|Dạ ba năm rồi. Hồi đầu em chỉ phục vụ bàn, sau đó chị quản lý dạy em pha.|3년 됐어요. 처음에는 서빙만 했는데 나중에 매니저 언니가 내리는 법을 가르쳐 주셨어요.
A|Hèn chi ly nào em pha cũng xuất sắc. {Anh} uống chỗ khác luôn luôn thấy thiếu thiếu.|어쩐지 내려 주는 잔마다 훌륭하더라고요. 다른 데서 마시면 언제나 뭔가 모자란 느낌이에요.
B|{Anh} khen vậy em vui lắm. Cà phê của {anh} nè, uống thử đi.|그렇게 칭찬해 주시니까 정말 기뻐요. 커피 나왔어요, 한번 드셔 보세요.
A|Ừm... đắng mà thơm, hậu ngọt nữa. Ngon thiệt đó em.|음... 쓴데 향이 좋고 끝맛은 달아요. 정말 맛있네요.
B|Dạ. Mà tiếc là tháng sau quán tạm thời đóng cửa hai tuần để sửa lại.|네. 그런데 아쉽게도 다음 달에 가게가 수리 때문에 두 주 동안 잠시 문을 닫아요.
A|Trời, hai tuần hả? Vậy {anh} biết uống ở đâu?|세상에, 두 주나요? 그럼 저는 어디서 마셔요?
B|Em chỉ {anh} cách pha phin ở nhà. Dễ lắm, mua cái phin với ít cà phê là được.|집에서 핀으로 내리는 법을 알려 드릴게요. 아주 쉬워요. 핀 하나랑 커피를 조금 사시면 돼요.
A|Thôi, {anh} mà pha thì đôi khi nước sôi còn bị khét. Hai tuần đó {anh} uống trà đá chờ em vậy!|아니에요, 제가 하면 가끔 끓는 물도 태워요. 그 두 주 동안은 아이스티를 마시면서 기다릴게요!""",
'hobby_07': """B|Bạn ơi, coi nè! Tui mới mua cây đàn ghi-ta, học được hai tuần rồi.|이것 봐! 기타를 새로 샀어. 배운 지 두 주 됐어.
A|Ghê vậy. Đàn thử một bài cho tui nghe đi.|대단한데. 한 곡 쳐서 들려줘 봐.
B|Khoan, để tui cắt móng tay đã. Thầy nói móng dài bấm dây hổng được.|잠깐, 손톱부터 깎을게. 선생님이 손톱이 길면 줄을 못 누른다고 하셨어.
A|Chuyên nghiệp dữ. Rồi, nghệ sĩ bắt đầu đi.|엄청 전문가 같네. 자, 예술가님, 시작해.
B|Bài này tui tập hoài mà tay trái vẫn chưa kiểm soát được. Bạn đừng cười nha.|이 곡은 계속 연습했는데 왼손이 아직 마음대로 안 돼. 웃지 마.
A|Hổng cười. Ủa, bài gì mà nghe quen quen?|안 웃어. 어, 무슨 곡인데 귀에 익어?
B|«Chúc mừng sinh nhật» đó. Tại tui đàn sai nhịp nên bạn nghe hổng ra.|«생일 축하합니다»야. 내가 박자를 틀려서 네가 못 알아들은 거야.
A|À, giờ mới nhận ra. Mà sao bạn muốn học đàn vậy?|아, 이제야 알겠다. 그런데 왜 기타를 배우고 싶어졌어?
B|Tháng sau công ty tui có sự kiện, ai cũng phải trình diễn một tiết mục trên sân khấu.|다음 달에 우리 회사에 행사가 있는데 누구나 무대에서 한 가지씩 공연해야 해.
A|Rồi bạn đăng ký đàn hả? Gan ghê.|그래서 기타를 치겠다고 신청했어? 배짱이 대단하네.
B|Tại năm ngoái tui hát, cả phòng im lặng luôn. Năm nay tui đổi qua đàn, biết đâu chiến thắng.|작년에 내가 노래를 불렀는데 방 안이 온통 조용해졌거든. 올해는 기타로 바꿨어. 혹시 이길지도 모르잖아.
A|Còn một tháng, tập kịp mà. Tui tin vô sức mạnh của sự chăm chỉ.|한 달 남았으니까 연습하면 돼. 나는 꾸준함의 힘을 믿어.
B|Cảm ơn bạn. Mà chết, tui vừa làm đứt một sợi dây rồi.|고마워. 그런데 큰일이다, 방금 줄을 하나 끊어 먹었어.
A|Hổng sao, còn năm sợi. Bạn cứ đàn tiếp, tui vỗ tay giữ nhịp cho.|괜찮아, 다섯 줄이 남았어. 계속 쳐, 내가 손뼉으로 박자를 맞춰 줄게.
B|Bữa đó bạn tới coi nha. Lỡ tui đàn dở thì bạn nhớ vỗ tay thiệt lớn.|그날 보러 와. 혹시 내가 못 치면 꼭 아주 크게 손뼉을 쳐 줘.
A|Chắc chắn rồi. Bạn mà đàn được hết bài là tui tự hào tới mức la lên luôn!|당연하지. 네가 한 곡을 끝까지 치기만 하면 나는 자랑스러워서 소리까지 지를 거야!""",
'hobby_09': """A|Cô ơi, con muốn mua một chậu cây để trong phòng. Mà con chưa trồng cây bao giờ.|아주머니, 방에 둘 화분을 하나 사고 싶어요. 그런데 식물을 키워 본 적이 없어요.
B|Vậy con lấy cây dễ sống thôi. Phòng con có nắng hông?|그럼 잘 자라는 걸로 가져가. 방에 볕이 들어?
A|Dạ ít lắm. Phòng con ở tầng hai, cửa sổ nhỏ xíu.|아주 조금요. 제 방은 2층이고 창문이 아주 작아요.
B|Vậy cây ráy này hợp nè. Nó ở trong rừng mọc dưới tán cây lớn, đâu cần nắng nhiều.|그럼 이 알로카시아가 맞겠네. 숲에서는 큰 나무 그늘 아래에서 자라서 볕이 많이 필요 없어.
A|Lá to đẹp ghê. Con có cần tưới thường xuyên hông cô?|잎이 크고 정말 예뻐요. 물을 자주 줘야 해요?
B|Một tuần hai lần thôi. Con tưới ngay gốc, đừng tưới lên lá. Thấy đất khô mới tưới.|일주일에 두 번이면 돼. 밑동에 바로 주고 잎에는 주지 마. 흙이 마른 걸 보고 나서 줘.
A|Dạ. Còn phân thì sao cô?|네. 거름은요?
B|Một tháng bón một lần, một muỗng nhỏ. Lá mà bám bụi thì con lấy khăn ướt lau.|한 달에 한 번, 작은 숟갈로 하나만 줘. 잎에 먼지가 앉으면 젖은 수건으로 닦아 주고.
A|Cây này có độc hông cô? Con hay để đồ ăn trên bàn.|이 식물에는 독이 있어요? 제가 책상에 먹을 걸 자주 올려놔서요.
B|Lá nó có độc nhẹ, đừng ăn là được. Mà ai lại đi ăn lá cây kiểng hả con?|잎에 독이 조금 있는데 먹지만 않으면 돼. 그런데 누가 화초 잎을 먹겠어?
A|Dạ con hỏi cho chắc thôi. Còn cái cây nhỏ nhỏ kế bên là cây gì vậy cô?|확실히 해 두려고 여쭤봤어요. 그 옆에 있는 조그만 식물은 뭐예요?
B|Cây kim tiền. Theo phong thủy thì để bàn làm việc là hút tiền vô.|금전수야. 풍수로는 책상에 두면 돈이 들어온대.
A|Thiệt hả cô? Vậy con lấy luôn cây đó, con đang cần tiền lắm.|정말요? 그럼 그것도 살게요. 저는 지금 돈이 아주 필요해요.
B|Ha ha. Vườn nhà cô trồng cả chục cây mà cô vẫn phải dậy từ lúc còn sương để bán hàng nè.|하하. 우리 집 마당에 열 그루도 넘게 심었는데 나는 아직도 이슬이 있을 때부터 일어나서 장사를 해.
A|Vậy chắc tại cô chưa để lên bàn. Con mua về để thử, giàu rồi con quay lại báo cô.|그럼 아마 책상 위에 안 올려놓으셔서 그럴 거예요. 제가 사 가서 시험해 보고 부자가 되면 다시 와서 알려 드릴게요.
B|Được. Mà trước mắt con trả tiền hai chậu cây đã, vậy là cây hút tiền con trước rồi đó!|그래. 그런데 우선 화분 두 개 값부터 내. 그러니까 이 나무가 네 돈부터 먼저 빨아들인 거야!""",
})
