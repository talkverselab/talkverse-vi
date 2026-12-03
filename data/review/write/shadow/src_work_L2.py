"""새 프롬프트 형식 L2 회화 — 주제 「학교·직장」 10편. Claude 가 쓴 밑글(2026-12-03). 절벽 L1·L2 에서 아직 안 나온 낱말을 넣음.
같은 반·동료는 tui·bạn 또는 anh/chị–em. {anh} = 남자판 anh · 여자판 chị."""
EP = {
'work_01': ['lớp mình', 'như vậy', 'thật sự', 'làm quen', 'cùng bàn'],
'work_02': ['kiểm tra', 'hoàn thành', 'làm sao', 'chép', 'tự làm'],
'work_03': ['run quá', 'hít thở', 'nội dung', 'tập trung', 'có vẻ'],
'work_04': ['nghe rõ hông', 'tắt tiếng', 'thông tin', 'vấn đề', 'mở máy'],
'work_05': ['ăn gì', 'hoặc', 'nhà hàng', 'lương', 'cuối tháng'],
'work_06': ['làm việc', 'vị trí', 'có gì cứ hỏi', 'nghề', 'anh chị'],
'work_07': ['lỗi của em', 'kiểm tra', 'thật ra', 'lần sau', 'cẩn thận'],
'work_08': ['thi xong', 'khó khăn', 'chắc chắn', 'tại sao', 'kệ đi'],
'work_09': ['lạnh run', 'tăng lên', 'thay đổi', 'chịu hổng nổi', 'quyết định'],
'work_10': ['tan làm', 'mệt muốn xỉu', 'cuộc sống', 'ba mẹ', 'tạm biệt'],
}
T = {
'work_01': """A|Chào bạn. Chỗ này có ai ngồi chưa?|안녕. 여기 자리 있어?
B|Chưa. Bạn mới vô lớp mình hả?|아니. 우리 반에 새로 왔어?
A|Ừ, bữa nay là buổi đầu tiên. Tui hơi lo.|응, 오늘이 첫날이야. 좀 걱정돼.
B|Lo gì. Cô giáo dễ lắm, mà bài tập thì nhiều.|걱정은 뭘. 선생님은 편한데 숙제가 많아.
A|Nhiều cỡ nào?|얼마나 많아?
B|Mỗi ngày viết hai chục câu.|매일 문장 스무 개를 써.
A|Hai chục câu? Thật sự tui mới biết có mười câu.|스무 개? 솔직히 나는 문장을 열 개밖에 몰라.
B|Vậy thì viết mười câu đó hai lần.|그럼 그 열 개를 두 번 써.
A|Ha ha, làm như vậy cũng được hả?|하하, 그렇게 해도 돼?
B|Tui làm vậy hoài, cô chưa nói gì.|나는 맨날 그렇게 해, 선생님이 아직 아무 말도 안 하셨어.
A|Vậy mình làm quen nha. Ngồi cùng bàn luôn.|그럼 우리 친하게 지내자. 짝이 되는 거야.
B|Được. Mà nếu cô hỏi thì tui hổng quen bạn đó nha.|좋아. 근데 선생님이 물으시면 나는 너를 모르는 거야.""",
'work_02': """B|Bạn làm bài tập xong chưa? Mai cô kiểm tra đó.|숙제 다 했어? 내일 선생님이 검사하셔.
A|Chưa. Tui mới hoàn thành được một nửa.|아직. 이제 절반을 끝냈어.
B|Câu ba bạn làm sao?|3번은 어떻게 했어?
A|Câu ba tui hổng hiểu gì hết.|3번은 하나도 모르겠어.
B|Tui cũng vậy. Còn câu bốn?|나도 그래. 4번은?
A|Câu bốn tui tính hỏi bạn đó.|4번은 너한테 물어보려고 했는데.
B|Ủa, vậy bạn làm được câu nào?|어, 그럼 너는 몇 번을 풀었어?
A|Câu một, viết tên với ngày tháng.|1번, 이름이랑 날짜 쓰기.
B|Trời đất. Thôi, cho tui chép câu một đi.|세상에. 됐어, 1번을 베끼게 해 줘.
A|Câu đó bạn phải tự làm chứ, tên bạn mà.|그건 네가 직접 써야지, 네 이름이잖아.
B|Ờ ha. Vậy mình ngồi làm chung, hai cái đầu chắc hơn một.|아 참. 그럼 같이 앉아서 하자, 머리 둘이 하나보다 낫겠지.
A|Hai cái đầu của mình cộng lại chắc mới bằng một.|우리 머리 둘을 합쳐야 겨우 하나일걸.""",
'work_03': """A|Tới lượt nhóm mình rồi. Tui run quá.|이제 우리 조 차례야. 너무 떨려.
B|Bình tĩnh. Hít thở sâu vô.|진정해. 숨을 깊이 들이쉬어.
A|Tui quên hết nội dung rồi.|내용을 다 까먹었어.
B|Có giấy mà, nhìn giấy đọc.|종이가 있잖아, 보고 읽어.
A|Tay tui run, đọc hổng được chữ nào.|손이 떨려서 한 글자도 못 읽겠어.
B|Vậy tập trung nhìn tui thôi, đừng nhìn ai hết.|그럼 나만 집중해서 봐, 다른 사람은 보지 마.
A|Nhìn bạn tui còn mắc cười hơn.|너를 보면 더 웃음이 나.
B|Mắc cười thì hết run. Tốt mà.|웃음이 나면 안 떨리잖아. 잘됐네.
A|Có vẻ cô đang nhìn mình kìa.|선생님이 우리를 보고 계신 것 같아.
B|Rồi, đi lên. Bạn nói phần đầu, tui nói phần sau.|자, 올라가자. 네가 앞부분을 말하고 내가 뒷부분을 말할게.
A|Phần đầu là gì?|앞부분이 뭐지?
B|"Xin chào cô và các bạn." Nói xong câu đó là hết run liền.|"선생님, 여러분, 안녕하세요." 그 말만 하면 바로 안 떨릴 거야.""",
'work_04': """B|Alô, {anh} nghe rõ hông?|여보세요, 잘 들리세요?
A|Nghe rõ. Mà sao hổng thấy mặt em?|잘 들려. 근데 왜 얼굴이 안 보이지?
B|Dạ, máy em có vấn đề. Chờ em chút.|네, 컴퓨터에 문제가 있어요. 잠깐만요.
A|Ừ. Em gởi thông tin cho khách chưa?|응. 손님한테 정보는 보냈어?
B|Dạ… dạ… rồi.|네… 네… 보냈어요.
A|Sao tiếng em nhỏ vậy?|왜 목소리가 그렇게 작아?
B|Dạ, tại em đang ở quán cà phê.|네, 지금 카페에 있어서요.
A|Ủa, {anh} nghe có tiếng sóng biển mà.|어, 파도 소리가 들리는데.
B|Dạ… quán cà phê gần biển đó {anh}.|네… 바다 근처 카페예요.
A|Em mở máy lên cho {anh} coi thử.|카메라를 켜서 좀 보여 줘 봐.
B|Dạ thôi, em tắt tiếng chút nha, sóng… à, quán ồn quá.|아니에요, 잠깐 소리를 끌게요, 파도… 아니, 카페가 너무 시끄러워서요.
A|Thôi được rồi. Nhớ đem hải sản về cho cả nhóm là được.|됐어. 팀 사람들 몫으로 해산물만 사 오면 돼.""",
'work_05': """A|Trưa nay mình ăn gì đây?|오늘 점심에 우리 뭘 먹지?
B|Cơm tấm hoặc bún bò, bạn chọn đi.|껌땀이나 분보, 네가 골라.
A|Hôm qua ăn cơm tấm rồi.|어제 껌땀을 먹었잖아.
B|Vậy bún bò.|그럼 분보.
A|Bún bò thì hôm kia ăn rồi.|분보는 그저께 먹었고.
B|Hay là ra nhà hàng mới mở kế bên?|아니면 옆에 새로 생긴 식당에 갈까?
A|Chỗ đó mắc lắm. Cuối tháng rồi, tui hết tiền.|거기는 너무 비싸. 월말이라 돈이 없어.
B|Tui cũng vậy. Chưa có lương mà.|나도 그래. 아직 월급이 안 나왔잖아.
A|Vậy còn bao nhiêu tiền thì ăn bấy nhiêu.|그럼 남은 돈만큼만 먹자.
B|Tui còn hai chục ngàn.|나는 2만 동이 남았어.
A|Tui còn mười lăm. Cộng lại được một ổ bánh mì với một ly trà đá.|나는 만 오천. 합치면 반미 하나에 냉차 한 잔이네.
B|Rồi, mỗi người nửa ổ. Có lương rồi mình ra nhà hàng trả thù.|좋아, 반씩 먹자. 월급이 나오면 식당에 가서 복수하는 거야.""",
'work_06': """B|Chào {anh}, em là Minh, mới vô làm việc bữa nay.|안녕하세요, 저는 민이고 오늘 처음 출근했어요.
A|Chào em. Em làm ở vị trí nào?|반가워. 무슨 일을 맡았어?
B|Dạ, em làm bên thiết kế.|네, 디자인 쪽에서 일해요.
A|Vậy ngồi kế {anh} rồi. Có gì cứ hỏi nha.|그럼 내 옆자리네. 뭐든 편하게 물어봐.
B|Dạ. {Anh} ơi, máy pha cà phê ở đâu?|네. 저기, 커피 기계는 어디에 있어요?
A|Cuối phòng. Mà nó hư ba tháng rồi.|사무실 끝에. 근데 석 달째 고장이야.
B|Dạ. Vậy còn máy in?|네. 그럼 프린터는요?
A|Cũng hư luôn.|그것도 고장이야.
B|Ủa, vậy ở đây cái gì còn chạy vậy {anh}?|어, 그럼 여기서 되는 게 뭐예요?
A|Máy lạnh. Chạy mạnh lắm, mai em nhớ đem áo khoác.|에어컨. 아주 세게 돼, 내일은 겉옷을 꼭 챙겨 와.
B|Dạ. Nghề này có vẻ cần sức khỏe ha {anh}.|네. 이 일은 체력이 필요한 것 같네요.
A|Ừ. Chào mừng em tới công ty. Mấy anh chị ở đây vui lắm.|응. 입사를 환영해. 여기 선배들은 다 재미있어.""",
'work_07': """A|Chị ơi, em xin lỗi. Lỗi của em.|저기, 죄송합니다. 제 잘못이에요.
B|Chuyện gì vậy em?|무슨 일이야?
A|Dạ, em gởi lộn thư cho khách.|네, 손님한테 메일을 잘못 보냈어요.
B|Gởi lộn sao?|어떻게 잘못 보냈는데?
A|Thật ra em tính gởi cho bạn em, mà bấm lộn tên khách.|사실 친구한테 보내려던 건데 손님 이름을 잘못 눌렀어요.
B|Trong thư em viết gì?|메일에 뭐라고 썼는데?
A|Dạ… "Trưa nay ăn bún đậu hông?"|네… "오늘 점심에 분더우 먹을래?"요.
B|Trời đất. Rồi khách trả lời chưa?|세상에. 그래서 손님이 답은 했어?
A|Dạ rồi. Khách nói "Ăn. Mấy giờ?"|네. "먹죠. 몇 시요?"라고 하셨어요.
B|Ha ha! Thôi, lần sau nhớ kiểm tra tên trước khi gởi nha.|하하! 됐어, 다음에는 보내기 전에 이름을 꼭 확인해.
A|Dạ, em sẽ cẩn thận hơn. Vậy trưa nay em có nên đi hông chị?|네, 더 조심할게요. 그럼 오늘 점심에 제가 가야 할까요?
B|Đi chứ. Khách mời mà. Nhớ trả tiền.|가야지. 손님이 응한 거잖아. 계산은 꼭 네가 해.""",
'work_08': """B|Thi xong rồi! Bạn làm bài được hông?|시험 끝났다! 잘 봤어?
A|Phần nghe khó khăn quá. Tui nghe như nghe nhạc.|듣기 부분이 너무 힘들었어. 노래를 듣는 줄 알았어.
B|Tui cũng vậy. Câu năm bạn chọn gì?|나도 그래. 5번은 뭘 골랐어?
A|Tui chọn B.|B를 골랐어.
B|Tui chọn C. Chắc chắn là C.|나는 C를 골랐어. 틀림없이 C야.
A|Tại sao?|왜?
B|Tại ba câu trước tui chọn B hết rồi.|앞의 세 문제를 전부 B로 골랐거든.
A|Trời, bạn làm bài kiểu đó hả?|아이고, 시험을 그렇게 봐?
B|Thì hổng biết thì phải chọn cho đều.|모르면 골고루 골라야지.
A|Thôi kệ đi, thi xong rồi. Đi ăn kem hông?|됐어, 이미 끝났잖아. 아이스크림 먹으러 갈래?
B|Đi. Ăn kem tui hổng cần chọn B hay C.|가자. 아이스크림은 B냐 C냐 고를 필요가 없으니까.
A|Có đó. Kem dừa hay kem sầu riêng?|있어. 코코넛 아이스크림이야, 두리안 아이스크림이야?""",
'work_09': """A|Bạn ơi, bạn có thấy lạnh hông?|저기, 안 추워?
B|Hông, tui thấy mát mà.|아니, 나는 시원한데.
A|Tui lạnh run luôn nè. Máy lạnh mấy độ vậy?|나는 덜덜 떨려. 에어컨이 몇 도야?
B|Mười tám độ.|18도.
A|Mười tám? Tăng lên chút được hông?|18도? 좀 올리면 안 돼?
B|Tăng lên thì tui nóng, làm hổng nổi.|올리면 내가 더워서 일을 못 해.
A|Còn tui lạnh, chịu hổng nổi.|나는 추워서 못 견디겠어.
B|Vậy hai mươi lăm độ nha?|그럼 25도로 할까?
A|Được, cảm ơn bạn.|좋아, 고마워.
B|Giỡn thôi. Hai mươi độ, hổng thay đổi nữa.|농담이야. 20도, 더는 안 바꿔.
A|Thôi được. Vậy tui quyết định mặc áo khoác, đội nón, quấn khăn.|알았어. 그럼 나는 겉옷을 입고 모자를 쓰고 목도리를 두르기로 정했어.
B|Nhìn bạn giống đi Đà Lạt ghê. Thôi, hai mươi hai độ đó.|너 꼭 달랏에 가는 사람 같다. 됐어, 22도로 해 줄게.""",
'work_10': """B|Tan làm rồi. Bạn về chưa?|퇴근 시간이야. 이제 가?
A|Về. Bữa nay mệt muốn xỉu.|가. 오늘은 피곤해서 쓰러질 것 같아.
B|Tui cũng vậy. Họp ba lần một ngày.|나도 그래. 하루에 회의를 세 번이나 했어.
A|Cuộc sống đi làm là vậy đó.|직장 생활이 그런 거지.
B|Bạn về nhà hay đi đâu?|집으로 가, 아니면 어디 들러?
A|Về gọi điện cho ba mẹ. Lâu rồi tui chưa gọi.|가서 부모님께 전화하려고. 전화한 지 오래됐어.
B|Ba mẹ bạn có hay hỏi "chừng nào về" hông?|부모님이 "언제 오니" 하고 자주 물으셔?
A|Hỏi hoài. Còn hỏi "ăn cơm chưa" nữa.|맨날 물으셔. "밥은 먹었니"도 물으시고.
B|Ba mẹ ở đâu cũng giống nhau ha.|부모님은 어디나 똑같네.
A|Ừ. Thôi, tui đi nha. Tạm biệt.|응. 그럼 나 간다. 안녕.
B|Tạm biệt. Mai gặp, nhớ ngủ sớm.|잘 가. 내일 봐, 일찍 자.
A|Bạn cũng vậy. Mai đừng họp ba lần nữa nha.|너도. 내일은 회의를 세 번 하지 말자.""",
}
