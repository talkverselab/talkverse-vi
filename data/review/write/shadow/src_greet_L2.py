"""새 프롬프트 형식(따라 말하기용) L2 회화 — 주제 「인사·만남」 10편. Claude 가 씀(2026-12-03).
{anh} = 학습자(A)가 남자면 anh, 여자면 chị. {name} = Alex / Stella. 나머지 줄은 남녀 같음."""
EP = {
'greet_01': ['dữ vậy', 'quá trời', 'khỏi', 'ngại quá', 'hàng xóm mà'], 
'greet_02': ['phải hông', 'quê muốn chết', 'hên ghê', 'đâu có', 'được luôn'],
'greet_03': ['hết trơn', 'yên tâm', 'chịu liền', 'hổng sao', 'hợp nhau'],
'greet_04': ['thiệt hông', 'chết rồi', 'giỡn thôi', 'hết hồn', 'yên tâm'],
'greet_05': ['cho con hỏi', 'quẹo phải', 'hổng sao', 'làm quà', 'nãy giờ'],
'greet_06': ['dễ ẹc', 'vậy thôi hả', 'lận', 'yếu xìu', 'quá trời'],
'greet_07': ['như cũ', 'ăn hoài', 'miệng dẻo', 'khách quen', 'thiếu gì'],
'greet_08': ['mì gói', 'khôn quá ha', 'bự chảng', 'tùm lum', 'hổng sao'],
'greet_09': ['của chung', 'xài', 'ghiền', 'ăn chung', 'coi như'],
'greet_10': ['được chứ', 'chịu hông', 'mắc cỡ', 'oẳn tù tì', 'hết trơn'],
}
T = {
'greet_01': """A|Chào chị, buổi sáng vui vẻ nha!|안녕하세요, 좋은 아침이에요!
B|Ủa, em dậy sớm dữ vậy?|어머, 왜 이렇게 일찍 일어났어?
A|Dạ, tại con gà nhà ai gáy quá trời.|네, 누구네 닭이 엄청 울어서요.
B|Trời đất ơi, gà nhà chị đó em.|아이고, 그거 우리 집 닭이야.
A|Ủa vậy hả? Dạ… nó gáy hay lắm chị.|어, 그래요? 아… 참 잘 울더라고요.
B|Thôi đi, khỏi nịnh. Em ăn sáng chưa?|됐어, 아부는 안 해도 돼. 아침은 먹었어?
A|Dạ chưa, em tính ra đầu hẻm mua bánh mì.|아직요, 골목 어귀에 나가서 반미를 사려고요.
B|Khỏi đi, qua đây ăn xôi với chị nè.|갈 것 없어, 이리 와서 나랑 찹쌀밥 먹자.
A|Thiệt hả chị? Ngại quá à.|정말요? 너무 죄송한데요.
B|Ngại gì mà ngại, hàng xóm mà.|죄송하긴 뭘, 이웃끼린데.
A|Dạ, em cảm ơn chị nha. Mai em hết giận con gà luôn.|네, 감사히 먹을게요. 내일부터는 닭한테 화 안 낼게요.
B|Ừ, mai nó kêu em dậy ăn xôi tiếp.|그래, 내일도 걔가 찹쌀밥 먹으라고 깨워 줄 거야.""",
'greet_02': """B|Ủa, hôm qua bạn cũng ngồi bàn này phải hông?|어, 어제도 이 자리에 앉아 있었죠?
A|Đúng rồi. Bạn ngồi kế cửa sổ, uống cà phê sữa đá.|맞아요. 창가에 앉아서 연유 커피를 마셨잖아요.
B|Trời, nhớ kỹ dữ vậy?|와, 그걸 그렇게 자세히 기억해요?
A|Tại bạn làm đổ ly nước lên máy tính mà.|컴퓨터에 물을 쏟았잖아요.
B|Thôi, đừng nhắc nữa, quê muốn chết.|아, 그 얘기는 그만해요, 창피해 죽겠어요.
A|Máy còn chạy hông?|컴퓨터는 아직 돼요?
B|Còn, hên ghê. Mà bạn là khách du lịch hả?|돼요, 정말 다행이죠. 그런데 여행 왔어요?
A|Ừ, mình mới tới Sài Gòn được ba ngày.|네, 사이공에 온 지 사흘 됐어요.
B|Ba ngày mà nói tiếng Việt giỏi vậy?|사흘 됐는데 베트남어를 그렇게 잘해요?
A|Đâu có, mình chỉ biết gọi cà phê thôi.|아니에요, 커피 주문하는 것밖에 몰라요.
B|Vậy mai ra đây, mình chỉ thêm cho.|그럼 내일 또 나와요, 내가 더 알려 줄게요.
A|Được luôn. Nhưng mai bạn ngồi xa ly nước ra nha.|좋아요. 대신 내일은 물컵에서 멀리 앉아요.""",
'greet_03': """B|Chào {anh}, {anh} mới tới nhóm lần đầu hả?|안녕하세요, 모임에 처음 오셨어요?
A|Ừ, lần đầu. {Anh} hơi run.|응, 처음이야. 좀 떨리네.
B|Run gì, ở đây ai cũng nói sai hết trơn.|떨긴요, 여기서는 다들 틀리게 말해요.
A|Vậy hả? Vậy thì {anh} yên tâm rồi.|그래? 그럼 안심이다.
B|Em tên Vy. Còn {anh} tên gì?|저는 비예요. 이름이 뭐예요?
A|{Anh} tên {name}. Vy học năm mấy rồi?|나는 {name}야. 비는 몇 학년이야?
B|Em năm ba. Em đang học tiếng Anh, mà khó muốn xỉu.|3학년이에요. 영어를 배우는데 어려워서 쓰러질 것 같아요.
A|Tiếng Việt cũng vậy đó. Mấy cái dấu làm {anh} nhức đầu.|베트남어도 그래. 성조 때문에 머리가 아파.
B|Vậy mình trao đổi đi. Em dạy dấu, {anh} dạy em tiếng Anh.|그럼 우리 서로 가르쳐 줘요. 저는 성조를 가르치고, 영어는 가르쳐 주세요.
A|Chịu liền. Nhưng {anh} dạy dở lắm nha.|바로 좋아. 그런데 나는 가르치는 걸 영 못해.
B|Hổng sao, em học cũng dở lắm.|괜찮아요, 저도 배우는 걸 영 못해요.
A|Vậy là hợp nhau quá rồi còn gì.|그럼 우리 딱 맞네.""",
'greet_04': """A|Xin lỗi, chỗ này có ai ngồi chưa bạn?|실례해요, 여기 자리 있어요?
B|Chưa, bạn ngồi đi.|아니요, 앉으세요.
A|Cảm ơn nha. Xe này đi Mũi Né phải hông bạn?|고마워요. 이 버스 무이네 가는 거 맞죠?
B|Ủa, xe này đi Đà Lạt mà bạn.|어, 이 버스는 달랏 가는데요.
A|Hả? Thiệt hông? Chết rồi!|네? 진짜요? 큰일 났네!
B|Giỡn thôi, đi Mũi Né đó.|장난이에요, 무이네 가요.
A|Trời ơi, hết hồn. Tim mình muốn rớt ra ngoài luôn.|아이고, 깜짝이야. 심장이 튀어나오는 줄 알았어요.
B|Xin lỗi nha. Tại mặt bạn nghiêm túc quá.|미안해요. 표정이 너무 진지해서요.
A|Lần đầu mình đi xe khách ở Việt Nam mà.|베트남에서 시외버스는 처음 타거든요.
B|Vậy để mình làm hướng dẫn viên cho. Miễn phí luôn.|그럼 내가 가이드를 해 줄게요. 공짜로요.
A|Hướng dẫn viên mà giỡn kiểu đó, mình hơi lo đó nha.|가이드가 그런 장난을 치니까 좀 걱정되는데요.
B|Yên tâm, tới nơi mình mới giỡn tiếp.|걱정 마요, 장난은 도착해서 또 칠게요.""",
'greet_05': """A|Chú ơi, cho con hỏi, chợ Bến Thành đi đường nào vậy chú?|아저씨, 뭐 좀 여쭤볼게요, 벤탄 시장은 어느 길로 가요?
B|Đi thẳng, tới ngã tư thì quẹo phải.|쭉 가다가 사거리에서 오른쪽으로 꺾어.
A|Dạ, đi bộ có xa hông chú?|네, 걸어가면 멀어요?
B|Chừng mười phút. Mà trời nắng dữ lắm đó.|한 10분. 그런데 햇볕이 엄청 세.
A|Dạ hổng sao, con có nón nè.|괜찮아요, 모자가 있어요.
B|Con ra đó mua gì?|가서 뭘 사려고?
A|Con tính mua cà phê làm quà.|선물로 커피를 사려고요.
B|Cà phê hả? Nhà chú bán cà phê nè, ngay sau lưng con đó.|커피? 우리 집이 커피를 파는데, 바로 네 뒤야.
A|Ủa, vậy mà nãy giờ chú chỉ đường cho con đi chợ?|어, 그런데 여태 시장 가는 길을 알려 주신 거예요?
B|Thì con hỏi đường mà, đâu có hỏi cà phê.|길을 물었잖아, 커피를 물은 게 아니고.
A|Dạ, vậy con khỏi đi nữa. Chú bán cho con hai bịch nha.|네, 그럼 안 가도 되겠네요. 두 봉지 주세요.
B|Rồi, chú tặng thêm ly cà phê đá, uống cho mát.|그래, 아이스 커피 한 잔을 덤으로 줄게, 시원하게 마셔.""",
'greet_06': """B|Sáng nào chú cũng thấy con chạy bộ ở đây.|아침마다 네가 여기서 뛰는 걸 보네.
A|Dạ, con chạy cho khỏe. Chú tập gì vậy chú?|네, 건강하려고 뛰어요. 아저씨는 무슨 운동을 하세요?
B|Chú tập dưỡng sinh. Con thử hông?|나는 건강 체조를 하지. 한번 해 볼래?
A|Dạ thử. Dễ hông chú?|네, 해 볼게요. 쉬워요?
B|Dễ ẹc. Giơ tay lên, hít vô, thở ra.|엄청 쉬워. 팔을 들고, 들이쉬고, 내쉬고.
A|Vậy thôi hả chú?|이게 다예요?
B|Ừ, làm một tiếng đồng hồ.|응, 이걸 한 시간 해.
A|Một tiếng lận hả? Con mỏi tay rồi nè.|한 시간이나요? 벌써 팔이 아픈데요.
B|Thanh niên gì mà yếu xìu vậy.|젊은 사람이 왜 이렇게 힘이 없어.
A|Chú bảy chục tuổi mà khỏe quá trời.|아저씨는 일흔이신데 정말 건강하시네요.
B|Ai nói bảy chục? Chú mới sáu mươi chín thôi.|누가 일흔이래? 아직 예순아홉이야.
A|Dạ, con xin lỗi. Chú trẻ hơn con tưởng… một tuổi.|죄송해요. 생각보다 젊으시네요… 한 살.""",
'greet_07': """B|Ủa, con lại tới nữa hả? Bữa nay ăn gì?|어, 또 왔어? 오늘은 뭘 먹을래?
A|Dạ, như cũ nha cô. Một ổ bánh mì thịt, hổng ớt.|네, 늘 먹던 걸로요. 고기 반미 하나, 고추는 빼고요.
B|Ăn hoài hổng ngán hả con?|맨날 먹어도 안 질리니?
A|Dạ hông. Bánh mì cô ngon nhứt xóm mà.|아니요. 아주머니 반미가 동네에서 제일 맛있잖아요.
B|Cái miệng dẻo ghê. Rồi, thêm chả cho con nè.|말도 예쁘게 하네. 자, 햄을 더 넣어 줄게.
A|Con cảm ơn cô. Bao nhiêu vậy cô?|감사합니다. 얼마예요?
B|Hai chục ngàn. Khách quen, cô hổng lấy thêm.|2만 동. 단골이라 더 안 받아.
A|Dạ, con gởi cô. Mai con ghé nữa nha.|네, 여기요. 내일 또 올게요.
B|Mai cô nghỉ bán rồi con ơi.|내일은 장사를 쉬는데.
A|Hả? Vậy mai con ăn gì bây giờ?|네? 그럼 저는 내일 뭘 먹어요?
B|Thì ăn phở, ăn cơm tấm. Sài Gòn thiếu gì đồ ăn.|쌀국수도 먹고 껌땀도 먹고. 사이공에 먹을 게 얼마나 많은데.
A|Dạ… mà con chỉ biết nói "một ổ bánh mì" thôi cô ơi.|네… 그런데 저는 "반미 하나요"밖에 말할 줄 몰라요.""",
'greet_08': """B|Bạn với mình chung nhóm nha. Bạn biết nấu ăn hông?|우리 같은 조예요. 요리할 줄 알아요?
A|Mình biết nấu mì gói thôi.|라면만 끓일 줄 알아요.
B|Vậy là hơn mình rồi. Mình nấu mì còn khét.|그럼 나보다 낫네요. 나는 라면도 태워요.
A|Ủa, vậy sao bạn đi học lớp này?|어, 그런데 왜 이 수업을 들어요?
B|Tại má mình bắt đi đó.|엄마가 가라고 해서요.
A|Rồi, bữa nay mình làm gỏi cuốn hả?|자, 오늘은 고이꾸온을 만드는 거죠?
B|Ừ. Bạn cuốn đi, mình ngồi coi cho.|네. 그쪽이 말아요, 나는 앉아서 봐 줄게요.
A|Khôn quá ha! Thôi, mỗi người cuốn một nửa.|머리 잘 쓰네요! 됐고, 반씩 말아요.
B|Rồi rồi. Ủa, sao cuốn của bạn bự chảng vậy?|알았어요. 어, 그쪽 건 왜 그렇게 커요?
A|Tại mình bỏ tôm nhiều quá.|새우를 너무 많이 넣어서요.
B|Còn của mình bị rách tùm lum rồi nè.|내 건 여기저기 다 찢어졌어요.
A|Hổng sao, gỏi cuốn rách thì mình kêu là gỏi trộn.|괜찮아요, 찢어진 고이꾸온은 비빔 샐러드라고 부르면 돼요.""",
'greet_09': """A|Bạn ơi, cái nồi này của ai vậy?|저기요, 이 냄비는 누구 거예요?
B|Của chung đó, bạn xài đi.|같이 쓰는 거예요, 써요.
A|Cảm ơn nha. Bạn nấu gì mà thơm dữ vậy?|고마워요. 뭘 만드는데 이렇게 냄새가 좋아요?
B|Mình kho cá. Bạn ăn được nước mắm hông?|생선 조림이요. 느억맘을 먹을 수 있어요?
A|Được chứ. Mình ghiền nước mắm luôn.|그럼요. 느억맘에 푹 빠졌어요.
B|Ghê vậy. Vậy lát ăn chung nha.|대단하네요. 그럼 이따 같이 먹어요.
A|Thiệt hả? Vậy mình góp trứng chiên.|정말요? 그럼 나는 계란부침을 낼게요.
B|Hay đó. Mà bạn ở phòng mấy?|좋네요. 그런데 몇 호실이에요?
A|Phòng sáu người, giường trên.|6인실, 위층 침대요.
B|Ủa, vậy bạn là người ngáy tối qua hả?|어, 그럼 어젯밤에 코를 곤 사람이 그쪽이에요?
A|Đâu có! Mình tưởng bạn ngáy chứ.|아니에요! 나는 그쪽이 고는 줄 알았는데요.
B|Thôi, coi như cái quạt nó ngáy đi.|됐어요, 선풍기가 곤 걸로 해요.""",
'greet_10': """B|{Anh} ơi, em hỏi cái này được hông?|저기요, 뭐 하나 물어봐도 돼요?
A|Được chứ, em hỏi đi.|그럼, 물어봐.
B|Em đang học tiếng Anh. {Anh} nói chuyện với em mười phút nha?|제가 영어를 배우고 있는데요. 10분만 얘기해 주실래요?
A|Được, mà {anh} cũng đang học tiếng Việt đó.|좋아, 그런데 나도 베트남어를 배우는 중이야.
B|Vậy năm phút tiếng Anh, năm phút tiếng Việt, chịu hông?|그럼 영어 5분, 베트남어 5분, 어때요?
A|Chịu. Ai nói trước?|좋아. 누가 먼저 해?
B|{Anh} nói trước đi, em mắc cỡ lắm.|먼저 하세요, 저는 부끄러워서요.
A|{Anh} cũng mắc cỡ. Hay là mình oẳn tù tì đi?|나도 부끄러워. 그럼 가위바위보를 할까?
B|Rồi. Oẳn tù tì ra cái gì, ra cái này!|좋아요. 가위바위보!
A|Em thua rồi nha. Nói đi.|네가 졌다. 말해 봐.
B|Ơ… hello. Hết rồi, em quên hết trơn.|어… 헬로. 끝이에요, 다 까먹었어요.
A|Hổng sao, {anh} cũng chỉ biết "xin chào" thôi.|괜찮아, 나도 "씬 짜오"밖에 몰라.""",
}
