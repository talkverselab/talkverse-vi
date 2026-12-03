"""새 프롬프트 형식 L3 회화 — 주제 「학교·직장」 7편. Claude 가 쓴 밑글(2026-12-03). 또래는 tui·bạn, 선배는 chị·em. 한 줄 두세 문장까지, 16줄."""
EP = {
'work_02': ['giải thích', 'tức là', 'sử dụng', 'phức tạp', 'thông minh', 'dễ dàng', 'hoàn toàn', 'thắc mắc'],
'work_03': ['diễn tập', 'tinh thần', 'áp lực', 'khả năng', 'thể hiện', 'thoải mái', 'chính xác', 'xuất hiện'],
'work_04': ['hợp tác', 'phụ trách', 'thông báo', 'hình ảnh', 'giải quyết', 'kế hoạch', 'có mặt', 'im lặng'],
'work_05': ['tùy', 'cháo', 'bánh xèo', 'hợp lý', 'lâu lâu', 'tranh thủ', 'công nhận', 'no'],
'work_07': ['phát hiện', 'hành động', 'chấp nhận', 'thông cảm', 'kinh nghiệm', 'nghi ngờ', 'giá trị', 'đàng hoàng'],
'work_08': ['kết thúc', 'áp lực', 'xứng đáng', 'tự do', 'ước mơ', 'sướng', 'tổ chức', 'biết đâu'],
'work_10': ['đầu tư', 'tiền bạc', 'giàu', 'nghèo', 'buôn bán', 'kế hoạch', 'tưởng tượng', 'hiện tại'],
}
T = {
'work_02': """B|Bạn làm bài tập ngữ pháp chưa? Tui có một thắc mắc mà nghĩ hoài hổng ra.|문법 숙제 했어? 궁금한 게 하나 있는데 아무리 생각해도 모르겠어.
A|Tui làm xong rồi. Bạn kẹt chỗ nào, tui giải thích cho.|나는 다 했어. 어디서 막혔어? 내가 설명해 줄게.
B|Câu số ba đó. Sao chỗ này sử dụng «được» mà hổng phải «bị»?|3번 문제야. 여기는 왜 «bị»가 아니라 «được»을 쓰는 거야?
A|À, «được» là chuyện tốt, «bị» là chuyện xấu. Tức là được khen, bị la.|아, «được»은 좋은 일이고 «bị»는 나쁜 일이야. 그러니까 칭찬은 «được», 꾸중은 «bị»야.
B|Ủa, bạn là người nước ngoài mà giải thích còn dễ hiểu hơn cô giáo.|어, 너는 외국 사람인데 선생님보다 더 알기 쉽게 설명하네.
A|Tại tui cũng từng sai y như vậy. Sai nhiều thì nhớ lâu.|나도 똑같이 틀린 적이 있어서 그래. 많이 틀리면 오래 기억해.
B|Thông minh ghê. Vậy câu số năm thì sao? Câu này phức tạp quá.|똑똑하다. 그럼 5번은? 이 문제는 너무 복잡해.
A|Câu này dài thôi chứ hổng khó. Bạn chia ra làm hai phần là dễ dàng liền.|이건 길기만 하고 어렵지는 않아. 두 부분으로 나누면 금방 쉬워져.
B|Chia ở đâu?|어디서 나눠?
A|Ở chữ «nhưng». Phần trước nói lý do, phần sau nói kết quả.|«nhưng»에서. 앞부분은 까닭을 말하고 뒷부분은 결과를 말해.
B|À, tui hiểu rồi! Hoàn toàn khác với cách tui nghĩ.|아, 알았다! 내가 생각한 방식이랑 완전히 다르네.
A|Giờ tới lượt bạn giúp tui. Tui nghe người ta nói lẹ là hổng hiểu gì hết.|이제 네가 나를 도와줄 차례야. 나는 사람들이 빨리 말하면 하나도 못 알아들어.
B|Cái đó dễ. Bạn cứ nói «nói chậm lại giùm tui» là xong.|그건 쉬워. «천천히 좀 말해 주세요»라고만 하면 끝이야.
A|Tui nói rồi, mà người ta lại nói lớn hơn chứ hổng chậm hơn.|말해 봤는데, 사람들이 더 천천히가 아니라 더 크게 말해.
B|Ha ha, ở đây ai cũng vậy đó. Vậy mỗi ngày tui nói chuyện với bạn mười phút nha.|하하, 여기 사람들은 다 그래. 그럼 내가 날마다 10분씩 너랑 이야기해 줄게.
A|Chốt. Bạn dạy tui nghe, tui dạy bạn ngữ pháp tiếng của bạn!|좋아, 정했어. 너는 나한테 듣기를 가르치고 나는 너한테 네 나라 말 문법을 가르칠게!""",
'work_03': """B|Mai tới lượt nhóm mình rồi. Tui run quá, tối qua ngủ hổng được.|내일이 우리 조 차례야. 너무 떨려서 어젯밤에 잠을 못 잤어.
A|Tui cũng vậy. Hay là mình diễn tập thêm một lần nữa?|나도 그래. 우리 한 번 더 연습해 볼까?
B|Được. Mà tui sợ nhất là đứng trước lớp rồi quên hết.|좋아. 그런데 나는 반 친구들 앞에 섰다가 다 잊어버리는 게 제일 무서워.
A|Bạn có khả năng nói tốt mà. Chỉ là áp lực quá thôi.|너는 말을 잘하는 능력이 있잖아. 부담이 너무 커서 그런 것뿐이야.
B|Bạn nói vậy cho tui lên tinh thần hả?|내 기운을 북돋우려고 그렇게 말하는 거야?
A|Hổng phải. Tuần trước bạn kể chuyện, cả lớp cười quá trời mà.|아니야. 지난주에 네가 이야기했을 때 반 친구들이 엄청 웃었잖아.
B|Tại lúc đó tui thoải mái. Còn thuyết trình thì phải nói cho chính xác.|그때는 내가 편안했으니까. 그런데 발표는 정확하게 말해야 하잖아.
A|Thì mình ghi mấy chữ chính ra giấy nhỏ. Quên thì liếc một cái.|그럼 중요한 낱말 몇 개를 작은 종이에 적자. 잊어버리면 슬쩍 한 번 보면 돼.
B|Cô có cho coi giấy hông?|선생님이 종이를 봐도 된다고 하셔?
A|Cô nói được coi, miễn đừng đọc hết là được.|봐도 된다고 하셨어. 다 읽지만 않으면 된대.
B|Vậy tui đỡ lo rồi. Bạn nói phần đầu hay phần sau?|그럼 걱정이 좀 줄었어. 너는 앞부분을 맡을래, 뒷부분을 맡을래?
A|Tui nói phần đầu. Tui thể hiện dở cũng được, người ta sẽ nhớ phần sau của bạn.|내가 앞부분을 할게. 내가 좀 못해도 괜찮아, 사람들은 네 뒷부분을 기억할 테니까.
B|Bạn tốt ghê. Vậy tập luôn đi. Tui bấm giờ nha.|너 정말 착하다. 그럼 바로 연습하자. 내가 시간을 잴게.
A|Khoan, cái hình này sao hổng xuất hiện trên màn hình?|잠깐, 이 그림은 왜 화면에 안 나타나지?
B|Tại bạn chưa cắm dây. Mai mà vậy là cả lớp cười trước khi mình nói đó.|네가 선을 안 꽂아서 그래. 내일도 이러면 우리가 말하기도 전에 반 친구들이 다 웃을 거야.
A|Vậy cũng tốt. Cả lớp cười rồi thì mình hết run!|그것도 좋네. 다들 웃고 나면 우리는 안 떨릴 테니까!""",
'work_04': """B|Alo, bạn nghe tui rõ hông? Hình ảnh bên bạn đứng im rồi.|여보세요, 내 말 잘 들려? 네 쪽 화면이 멈췄어.
A|Nghe được mà hơi rè. Chờ tui chút, tui đổi qua mạng khác.|들리긴 하는데 좀 지지직거려. 잠깐만 기다려, 다른 인터넷으로 바꿀게.
B|Lẹ nha. Năm phút nữa là sếp có mặt rồi đó.|빨리 해. 5분 뒤면 팀장님이 들어오셔.
A|Được rồi nè. Giờ bạn thấy tui chưa?|이제 됐어. 이제 내가 보여?
B|Thấy rồi. Mà sao sau lưng bạn có cái quần đang phơi vậy?|보여. 그런데 네 뒤에 왜 바지가 널려 있어?
A|Chết! Tui quên dẹp. Chờ tui xoay máy qua hướng khác.|이런! 치우는 걸 깜빡했어. 기다려 봐, 컴퓨터를 다른 쪽으로 돌릴게.
B|Ha ha. Mà bữa nay ai phụ trách ghi lại nội dung họp?|하하. 그런데 오늘 회의 내용은 누가 맡아서 적어?
A|Hôm qua có thông báo là tới lượt tui. Tui chuẩn bị giấy rồi.|어제 내 차례라고 공지가 왔어. 종이는 준비해 놨어.
B|Tốt. Bữa nay họp về kế hoạch hợp tác với bên Đà Nẵng đó.|좋아. 오늘은 다낭 쪽과 협력하는 계획에 대한 회의야.
A|Tui biết. Mà lỡ sếp hỏi tui bằng tiếng Việt lẹ quá thì sao?|알아. 그런데 팀장님이 베트남어로 너무 빨리 물어보시면 어떡하지?
B|Thì bạn cứ im lặng ba giây, tui sẽ nhắn câu trả lời cho bạn.|그러면 3초만 가만히 있어. 내가 문자로 답을 보내 줄게.
A|Cách giải quyết này nghe hơi gian nha.|이 해결 방법은 좀 치사하게 들리는데.
B|Gian gì đâu, làm chung nhóm thì giúp nhau thôi.|치사하긴, 같은 팀이면 서로 돕는 거지.
A|Vậy cảm ơn bạn trước. Ủa, sếp vô rồi kìa. Sao sếp nói mà hổng có tiếng?|그럼 미리 고마워. 어, 팀장님 들어오셨다. 왜 말씀하시는데 소리가 안 나지?
B|Sếp quên mở tiếng. Ai nói với sếp bây giờ?|소리 켜는 걸 잊으셨어. 누가 팀장님한테 말씀드리지?
A|Để tui. Tui là người nước ngoài, nói gì sếp cũng cười thôi!|내가 할게. 나는 외국 사람이라서 무슨 말을 해도 팀장님이 웃으실 거야!""",
'work_05': """B|Mười hai giờ rồi. Trưa nay bạn muốn ăn gì?|벌써 12시네. 오늘 점심에는 뭘 먹고 싶어?
A|Tùy bạn. Tui ăn gì cũng được.|너 좋을 대로 해. 나는 뭘 먹어도 돼.
B|Đừng nói «tùy» nha, câu đó khó nhất luôn. Bạn chọn đi.|«좋을 대로»라고 하지 마, 그 말이 제일 어려워. 네가 골라.
A|Vậy… cơm tấm hông? Hôm qua ăn rồi mà tui vẫn thèm.|그럼… 껌떰 어때? 어제 먹었는데도 또 먹고 싶어.
B|Hôm qua ăn rồi thì đổi món đi. Lâu lâu mình ăn bánh xèo cho lạ miệng.|어제 먹었으면 다른 걸 먹자. 어쩌다 한 번은 색다르게 반쌔오를 먹자.
A|Bánh xèo thì ngon, mà quán đó xa, đi về hổng kịp giờ làm.|반쌔오는 맛있지만 그 가게는 멀어서 다녀오면 근무 시간에 못 맞춰.
B|Ừ ha. Vậy ăn cháo ở đầu hẻm, gần mà lẹ.|그렇네. 그럼 골목 어귀에서 죽을 먹자. 가깝고 빨라.
A|Cháo hả? Trời nóng vầy mà ăn cháo nóng thì đổ mồ hôi chết.|죽? 이렇게 더운 날 뜨거운 죽을 먹으면 땀이 엄청 날 텐데.
B|Bạn nói «tùy» mà món nào cũng chê hết vậy?|«좋을 대로»라고 해 놓고 왜 메뉴마다 다 싫다고 해?
A|Xin lỗi. Tui hổng chê, tui chỉ nói lý do thôi mà.|미안. 싫다는 게 아니라 까닭을 말한 것뿐이야.
B|Thôi vầy đi, mình ăn bún thịt nướng. Mát, lẹ, lại gần.|그럼 이렇게 하자. 분팃느엉을 먹자. 시원하고 빠르고 가깝기까지 해.
A|Hợp lý. Công nhận bạn chọn giỏi thiệt.|그게 좋겠다. 네가 정말 잘 고른다는 건 인정해.
B|Chứ sao. Ăn xong còn tranh thủ uống ly cà phê nữa.|당연하지. 다 먹고 나서 짬을 내서 커피도 한 잔 마시자.
A|Được. Mà bữa nay tới lượt ai trả tiền?|좋아. 그런데 오늘은 누가 낼 차례야?
B|Lượt bạn. Hôm qua tui trả cơm tấm rồi.|네 차례야. 어제 껌떰은 내가 냈어.
A|Hèn chi hôm qua bạn kêu thêm sườn. Vậy bữa nay tui cũng kêu thêm cho no!|어쩐지 어제 네가 갈비를 더 시키더라. 그럼 오늘은 나도 배부르게 더 시킬 거야!""",
'work_07': """A|Chị ơi, em có chuyện phải nói. Em mới phát hiện ra mình làm sai rồi.|선배님, 드릴 말씀이 있어요. 제가 실수한 걸 방금 알았어요.
B|Sai chuyện gì vậy em? Bình tĩnh nói chị nghe.|무슨 실수를 했어? 차분하게 말해 봐.
A|Dạ, em gửi lộn bảng giá cũ cho khách. Giá trong đó thấp hơn giá bây giờ.|네, 손님께 예전 가격표를 잘못 보냈어요. 거기 적힌 값이 지금 값보다 낮아요.
B|Gửi lúc nào? Khách trả lời chưa?|언제 보냈어? 손님이 답했어?
A|Dạ mới sáng nay, khách chưa trả lời. Em xin lỗi chị, em tệ quá.|오늘 아침에 보냈고 아직 답은 없어요. 죄송해요, 제가 너무 못났어요.
B|Thôi, sai thì sửa. Em hành động lẹ vậy là tốt rồi.|됐어, 틀렸으면 고치면 돼. 이렇게 빨리 움직인 건 잘한 거야.
A|Dạ, giờ em nên làm gì trước?|네, 이제 뭐부터 해야 할까요?
B|Em viết thư xin lỗi, gửi kèm bảng giá mới. Nói thiệt là mình nhầm.|사과 메일을 쓰고 새 가격표를 같이 보내. 우리가 착각했다고 솔직하게 말하고.
A|Lỡ khách hổng chấp nhận giá mới thì sao chị?|손님이 새 가격을 받아들이지 않으면 어떡하죠?
B|Khách quen mà, giải thích đàng hoàng thì người ta thông cảm thôi.|단골이잖아. 제대로 설명하면 이해해 줄 거야.
A|Dạ. Em sợ khách nghi ngờ công ty mình làm ăn hổng kỹ.|네. 손님이 우리 회사가 일을 꼼꼼하게 하지 않는다고 의심할까 봐 걱정돼요.
B|Nhận sai sớm thì người ta càng tin. Cái đó mới có giá trị.|잘못을 일찍 인정하면 사람들은 더 믿어 줘. 그게 정말 값진 거야.
A|Em hiểu rồi. Em viết liền, chị coi giùm em trước khi gửi nha.|알겠어요. 바로 쓸게요. 보내기 전에 한번 봐 주세요.
B|Được. Hồi mới đi làm chị còn gửi lộn thư cho sếp nữa kìa.|그래. 나는 신입일 때 메일을 팀장님한테 잘못 보낸 적도 있어.
A|Thiệt hả chị? Thư gì vậy?|정말요? 무슨 메일이었어요?
B|Thư chị than là sếp nói nhiều. Nhờ vậy chị mới có kinh nghiệm để chỉ em đó!|팀장님이 말이 많다고 투덜거린 메일이었어. 그 덕분에 너한테 알려 줄 경험이 생긴 거야!""",
'work_08': """B|Thi xong rồi! Cuối cùng cũng kết thúc. Tui muốn la lên một cái quá.|시험 끝났다! 드디어 끝났어. 소리를 한번 지르고 싶어.
A|La đi, ai cấm đâu. Mấy tuần nay áp lực ghê, tui toàn ngủ có bốn tiếng.|질러, 누가 말려. 요 몇 주는 부담이 엄청났어. 나는 계속 네 시간만 잤어.
B|Bạn làm bài được hông?|너는 시험 잘 봤어?
A|Phần nghe thì tạm được. Phần viết thì tui viết lộn dấu hỏi với dấu ngã hoài.|듣기는 그럭저럭 봤어. 쓰기는 물음표 성조랑 물결 성조를 계속 헷갈려서 썼어.
B|Cái đó người Việt còn lộn mà. Bạn học có mấy tháng mà vậy là giỏi rồi.|그건 베트남 사람도 헷갈려. 너는 몇 달밖에 안 배웠는데 그 정도면 잘하는 거야.
A|Cảm ơn bạn. Giờ thì tự do rồi, mình xứng đáng được đi chơi một bữa.|고마워. 이제 자유니까 우리는 하루쯤 놀러 갈 자격이 있어.
B|Chứ sao. Lớp mình tính tổ chức đi ăn tối nay đó, bạn đi hông?|당연하지. 우리 반이 오늘 저녁에 밥 먹는 자리를 마련한다는데, 갈래?
A|Đi chứ. Ăn ở đâu?|가야지. 어디서 먹어?
B|Quán lẩu gần trường. Thầy cũng tới nữa.|학교 근처 전골집에서. 선생님도 오신대.
A|Thầy tới hả? Vậy tui có phải nói tiếng Việt suốt hông?|선생님이 오셔? 그럼 나는 계속 베트남어로 말해야 해?
B|Thi xong rồi thì nói sai cũng hổng bị trừ điểm đâu.|시험이 끝났으니까 틀리게 말해도 점수가 깎이지 않아.
A|Nghe sướng ghê. Mà thi xong rồi bạn tính làm gì?|그 말 들으니 정말 좋다. 그런데 시험이 끝났으니 너는 뭘 할 생각이야?
B|Tui có ước mơ đi du học. Biết đâu sang năm tui qua nước bạn.|나는 유학을 가는 게 꿈이야. 어쩌면 내년에 너희 나라에 갈지도 몰라.
A|Thiệt hả? Vậy lúc đó tới lượt tui dẫn bạn đi chơi.|정말? 그럼 그때는 내가 너를 데리고 놀러 다닐 차례네.
B|Nhớ nha. Mà bạn phải dạy tui tiếng của bạn trước đó.|꼭이야. 그런데 그 전에 네 나라 말을 나한테 가르쳐 줘야 해.
A|Được. Bài đầu tiên: «thi xong rồi, đi ăn thôi»!|좋아. 첫 수업은 «시험 끝났다, 밥 먹으러 가자»야!""",
'work_10': """B|Về chung nha. Bữa nay mệt ghê, tui chỉ muốn về nhà nằm thôi.|같이 퇴근하자. 오늘 정말 피곤해서 집에 가서 눕고만 싶어.
A|Tui cũng vậy. Mà sao dạo này bạn hay coi điện thoại lúc nghỉ trưa vậy?|나도 그래. 그런데 요즘 왜 점심시간에 휴대폰을 자주 봐?
B|Tui đang học đầu tư. Lương mình đâu có nhiều, phải tính đường dài.|투자를 공부하는 중이야. 우리 월급이 많지 않으니까 멀리 내다봐야지.
A|Đầu tư cái gì? Tui nghe là thấy sợ mất tiền rồi.|뭐에 투자해? 나는 듣기만 해도 돈을 잃을까 봐 겁나.
B|Mới tập thôi, mỗi tháng để ra một ít. Tui đâu có mơ giàu lẹ.|이제 막 연습하는 거야. 달마다 조금씩 떼어 놓아. 빨리 부자가 되기를 바라는 건 아니야.
A|Vậy còn đỡ. Tui thì có bao nhiêu tiền bạc là xài hết bấy nhiêu.|그럼 다행이네. 나는 돈이 생기는 대로 다 써 버려.
B|Vậy sao được. Hiện tại mình còn trẻ, sau này già thì sao?|그러면 안 되지. 지금은 우리가 젊지만 나중에 늙으면 어떡해?
A|Bạn nói giống má tui quá. Vậy kế hoạch của bạn là gì?|너 우리 엄마처럼 말한다. 그럼 네 계획은 뭐야?
B|Năm năm nữa tui muốn mở một tiệm nhỏ, buôn bán đồ ăn sáng.|5년 뒤에 작은 가게를 열어서 아침거리를 팔고 싶어.
A|Bán gì? Bánh mì hả?|뭘 팔 건데? 반미?
B|Xôi. Xôi của má tui ngon lắm, sáng nào cả xóm cũng xếp hàng.|찹쌀밥. 우리 엄마 찹쌀밥이 정말 맛있어서 아침마다 온 동네 사람들이 줄을 서.
A|Nghe là muốn ăn rồi. Tui tưởng tượng ra cái bảng hiệu luôn.|듣기만 해도 먹고 싶다. 간판까지 눈앞에 그려져.
B|Bảng hiệu ghi gì?|간판에는 뭐라고 써?
A|«Xôi má tui». Nghèo hay giàu gì ăn cũng được.|«우리 엄마 찹쌀밥». 가난한 사람이든 부자든 누구나 먹을 수 있는 거지.
B|Tên hay đó! Vậy bạn có muốn góp tiền chung với tui hông?|이름 좋다! 그럼 너도 나랑 같이 돈을 보탤래?
A|Tiền thì tui chưa có, nhưng tui xin làm khách đầu tiên, ngày nào cũng ăn!|돈은 아직 없지만 내가 첫 손님이 될게. 날마다 먹을 거야!""",
}
