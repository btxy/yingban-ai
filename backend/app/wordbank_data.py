"""英语高频词库数据（500+ 词，覆盖四六级/考研核心词汇）。

数据格式（每行）：word|中文释义|英文例句|音标
- 释义简洁准确，例句自然且包含该词，便于语境记忆；
- 音标为英式/通用读法，个别词留空由前端降级处理。
该文件被 ai_engine.py 加载，供识图提取、词库查询、单词游戏、背单词模块共用。
"""

_RAW = r"""
abandon|放弃；抛弃|He had to abandon his car in the deep snow.|/əˈbændən/
ability|能力；才能|She has the ability to learn languages quickly.|/əˈbɪləti/
able|能够的；有能力的|Will you be able to come to the meeting?|/ˈeɪbl/
abnormal|异常的；不正常的|The doctor noticed an abnormal heartbeat.|/æbˈnɔːml/
absorb|吸收；使全神贯注|Plants absorb water through their roots.|/əbˈzɔːb/
abstract|抽象的；摘要|Beauty is an abstract concept hard to define.|/ˈæbstrækt/
academic|学术的；学业的|Her academic performance has improved greatly.|/ˌækəˈdemɪk/
accept|接受；认可|I accept your apology and let it go.|/əkˈsept/
access|通道；使用权；访问|Students have free access to the library.|/ˈækses/
accident|事故；意外|The accident happened at the busy crossing.|/ˈæksɪdənt/
accompany|陪伴；伴随|She accompanied her friend to the hospital.|/əˈkʌmpəni/
accomplish|完成；实现|We accomplished the task ahead of schedule.|/əˈkʌmplɪʃ/
account|账户；描述；解释|Please give an account of what happened.|/əˈkaʊnt/
accurate|准确的；精确的|The report gives an accurate description.|/ˈækjərət/
accuse|指控；指责|He was accused of stealing the money.|/əˈkjuːz/
achieve|实现；达到|If you keep trying, you will achieve your goal.|/əˈtʃiːv/
acquire|获得；学到|Children acquire language naturally.|/əˈkwaɪə(r)/
across|穿过；在对面|We walked across the bridge at sunset.|/əˈkrɒs/
act|行动；表演|We must act quickly before it is too late.|/ækt/
active|活跃的；积极的|She is an active member of the club.|/ˈæktɪv/
activity|活动；行动|Outdoor activities are good for health.|/ækˈtɪvəti/
actually|实际上；事实上|Actually, I have never been there before.|/ˈæktʃuəli/
adapt|适应；改编|It took him time to adapt to the new school.|/əˈdæpt/
add|增加；添加|Please add some sugar to the coffee.|/æd/
addition|增加；附加物|In addition, the plan saves money.|/əˈdɪʃn/
address|地址；演讲；处理|The letter was sent to the wrong address.|/əˈdres/
adequate|足够的；适当的|The room is adequate for two people.|/ˈædɪkwət/
adjust|调整；适应|You can adjust the seat to a comfortable position.|/əˈdʒʌst/
admire|钦佩；欣赏|I admire her courage and determination.|/ədˈmaɪə(r)/
admit|承认；准许进入|He admitted that he had made a mistake.|/ədˈmɪt/
adopt|采用；收养|They decided to adopt a child last year.|/əˈdɒpt/
advance|前进；进步；预先|Science has made great advances in recent years.|/ədˈvɑːns/
advantage|优势；有利条件|Speaking English well is a big advantage.|/ədˈvɑːntɪdʒ/
adventure|冒险；奇遇|The trip to the mountains was an adventure.|/ədˈventʃə(r)/
advertise|做广告；宣传|The product was advertised on television.|/ˈædvətaɪz/
advice|建议；忠告|Can you give me some advice on learning English?|/ədˈvaɪs/
affect|影响；感染|The weather greatly affects our mood.|/əˈfekt/
afford|负担得起；提供|I cannot afford such an expensive car.|/əˈfɔːd/
afraid|害怕的；担心的|Do not be afraid of making mistakes.|/əˈfreɪd/
agent|代理人；中介|He works as a travel agent.|/ˈeɪdʒənt/
agree|同意；赞成|We agree on the main points of the plan.|/əˈɡriː/
agreement|协议；一致|They reached an agreement after long talks.|/əˈɡriːmənt/
ahead|在前面；提前|We finished the work ahead of time.|/əˈhed/
aim|目标；瞄准|Her aim is to become a doctor.|/eɪm/
air|空气；天空；气氛|The air in the mountains is fresh.|/eə(r)/
alarm|警报；惊恐|The fire alarm woke everyone up.|/əˈlɑːm/
alert|警觉的；提醒|Be alert for any unexpected changes.|/əˈlɜːt/
alive|活着的；活跃的|The fish is still alive.|/əˈlaɪv/
allow|允许；准许|We are not allowed to use phones in class.|/əˈlaʊ/
almost|几乎；差不多|I have almost finished the book.|/ˈɔːlməʊst/
alone|单独；独自|He lives alone in a small apartment.|/əˈləʊn/
along|沿着；一起|We walked along the river for miles.|/əˈlɒŋ/
already|已经；早已|I have already sent the email.|/ɔːlˈredi/
also|也；而且|She is a teacher and also a writer.|/ˈɔːlsəʊ/
although|虽然；尽管|Although it rained, we enjoyed the trip.|/ɔːlˈðəʊ/
always|总是；一直|He is always ready to help others.|/ˈɔːlweɪz/
amaze|使惊讶|The news amazed everyone in the room.|/əˈmeɪz/
ambition|野心；抱负|His ambition is to start his own company.|/æmˈbɪʃn/
among|在……之中|She is popular among her classmates.|/əˈmʌŋ/
amount|数量；总额|A large amount of water was wasted.|/əˈmaʊnt/
amuse|使发笑；使愉快|The funny story amused the children.|/əˈmjuːz/
analyse|分析|We need to analyse the data carefully.|/ˈænəlaɪz/
ancient|古代的；古老的|We visited an ancient temple yesterday.|/ˈeɪnʃənt/
anger|愤怒；生气|He could not hide his anger.|/ˈæŋɡə(r)/
angle|角度；角|Look at the problem from a different angle.|/ˈæŋɡl/
announce|宣布；通告|They announced the winner at the ceremony.|/əˈnaʊns/
annoy|使恼怒；打扰|The noise really annoyed me.|/əˈnɔɪ/
answer|回答；答案|Please answer the question in English.|/ˈɑːnsə(r)/
anxious|焦虑的；渴望的|She felt anxious before the exam.|/ˈæŋkʃəs/
anyone|任何人|Is anyone here familiar with the rule?|/ˈeniwʌn/
anything|任何事|I will do anything to help you.|/ˈeniθɪŋ/
anyway|无论如何；不管怎样|It is late; anyway, let us leave now.|/ˈeniweɪ/
apart|分开；相隔|The two brothers live far apart.|/əˈpɑːt/
apologize|道歉|I apologize for being late.|/əˈpɒlədʒaɪz/
appear|出现；显得|A rainbow appeared after the rain.|/əˈpɪə(r)/
apple|苹果|An apple a day keeps the doctor away.|/ˈæpl/
apply|申请；应用|I want to apply for this scholarship.|/əˈplaɪ/
appoint|任命；约定|She was appointed manager last month.|/əˈpɔɪnt/
appreciate|欣赏；感激|I really appreciate your help.|/əˈpriːʃieɪt/
approach|方法；接近|A new approach to teaching was tried.|/əˈprəʊtʃ/
appropriate|合适的；恰当的|Please wear appropriate clothes for the interview.|/əˈprəʊpriət/
approve|赞成；批准|The committee approved the proposal.|/əˈpruːv/
area|区域；面积|This area is famous for its lakes.|/ˈeəriə/
argue|争论；主张|They argued about the best solution.|/ˈɑːɡjuː/
arise|出现；产生|New problems may arise during the project.|/əˈraɪz/
arm|手臂；武器|He broke his arm in the accident.|/ɑːm/
arrange|安排；排列|I will arrange a meeting for tomorrow.|/əˈreɪndʒ/
arrive|到达；抵达|We arrived at the station late.|/əˈraɪv/
article|文章；物品；冠词|She published an article in the newspaper.|/ˈɑːtɪkl/
artist|艺术家；画家|The artist painted a beautiful landscape.|/ˈɑːtɪst/
ashamed|羞愧的|He felt ashamed of his behaviour.|/əˈʃeɪmd/
ask|问；请求|May I ask you a question?|/ɑːsk/
asleep|睡着的|The baby fell asleep quickly.|/əˈsliːp/
aspect|方面；层面|We considered every aspect of the plan.|/ˈæspekt/
assess|评估；评定|Teachers assess students' progress.|/əˈses/
assign|分配；布置|The teacher assigned us a lot of homework.|/əˈsaɪn/
assist|帮助；辅助|The nurse assisted the doctor in the operation.|/əˈsɪst/
assume|假定；认为|I assume you have read the report.|/əˈsjuːm/
astonish|使惊讶|The result astonished everyone.|/əˈstɒnɪʃ/
athlete|运动员|The athlete trained hard every day.|/ˈæθliːt/
atmosphere|气氛；大气|The restaurant has a warm atmosphere.|/ˈætməsfɪə(r)/
attach|附上；系上|Please attach your photo to the form.|/əˈtætʃ/
attack|攻击；袭击|The city was attacked at dawn.|/əˈtæk/
attempt|尝试；努力|He made an attempt to climb the mountain.|/əˈtempt/
attend|参加；出席|I will attend the conference next week.|/əˈtend/
attention|注意；关注|Please pay attention to the details.|/əˈtenʃn/
attitude|态度；看法|A positive attitude helps you succeed.|/ˈætɪtjuːd/
attract|吸引|The bright lights attracted a crowd.|/əˈtrækt/
audience|观众；听众|The audience applauded loudly.|/ˈɔːdiəns/
author|作者；作家|Who is the author of this novel?|/ˈɔːθə(r)/
available|可获得的；有空的|The book is available in the library.|/əˈveɪləbl/
avoid|避免；躲开|We should avoid making the same mistake.|/əˈvɔɪd/
awake|醒着的；唤醒|I was awake most of the night.|/əˈweɪk/
award|奖品；授予|She won an award for her essay.|/əˈwɔːd/
aware|意识到的；知道的|Are you aware of the risks?|/əˈweə(r)/
awful|糟糕的；可怕的|The weather was awful yesterday.|/ˈɔːfl/
balance|平衡；余额|It is important to keep a balance between work and rest.|/ˈbæləns/
basic|基本的；基础的|You need a basic understanding of grammar.|/ˈbeɪsɪk/
basis|基础；根据|The story is based on a real event.|/ˈbeɪsɪs/
bear|承受；忍受；熊|I cannot bear the noise any more.|/beə(r)/
beat|打败；敲打；节拍|Our team beat theirs in the final.|/biːt/
beautiful|美丽的|The sunset is so beautiful that I want to take a photo.|/ˈbjuːtɪfl/
become|变成；成为|She became a famous singer.|/bɪˈkʌm/
before|在……之前|Finish your homework before dinner.|/bɪˈfɔː(r)/
begin|开始|The meeting will begin at nine.|/bɪˈɡɪn/
behave|表现；举止|The children behaved well at the party.|/bɪˈheɪv/
behind|在……后面|The sun is behind the clouds.|/bɪˈhaɪnd/
believe|相信；认为|I believe you will succeed.|/bɪˈliːv/
belong|属于|This book belongs to me.|/bɪˈlɒŋ/
below|在……下面|The temperature is below zero.|/bɪˈləʊ/
benefit|益处；受益|Exercise brings many health benefits.|/ˈbenɪfɪt/
beside|在……旁边|She sat beside me during the film.|/bɪˈsaɪd/
besides|此外；除……之外|Besides English, he speaks French.|/bɪˈsaɪdz/
bet|打赌；确信|I bet he will be late again.|/bet/
better|更好的；改善|You will feel better after a rest.|/ˈbetə(r)/
between|在……之间|There is a park between the two buildings.|/bɪˈtwiːn/
beyond|超过；在……之外|The task is beyond my ability.|/bɪˈjɒnd/
big|大的；重要的|This is a big decision for our team.|/bɪɡ/
bill|账单；法案|The waiter brought the bill.|/bɪl/
bit|一点；少量|I know a bit about computers.|/bɪt/
blame|责备；归咎|Do not blame others for your mistake.|/bleɪm/
blank|空白的；空白处|Fill in the blanks with the correct words.|/blæŋk/
blow|吹；打击|The wind blew the leaves away.|/bləʊ/
blue|蓝色的；忧郁的|The sky is clear and blue today.|/bluː/
board|木板；董事会；上车|We boarded the plane on time.|/bɔːd/
boast|吹嘘；自豪地拥有|The city boasts a long history.|/bəʊst/
book|书；预订|This book is really worth reading.|/bʊk/
boring|无聊的；令人厌烦的|The lecture was so boring that I slept.|/ˈbɔːrɪŋ/
borrow|借入|Can I borrow your pen for a moment?|/ˈbɒrəʊ/
boss|老板；上司|My boss asked me to work overtime.|/bɒs/
bother|打扰；费心|Do not bother about the small details.|/ˈbɒðə(r)/
bottom|底部|The answer is at the bottom of the page.|/ˈbɒtəm/
bowl|碗|She put the soup in a bowl.|/bəʊl/
brain|大脑；智力|Exercise is good for the brain.|/breɪn/
branch|分支；树枝；分行|The bank opened a new branch downtown.|/brɑːntʃ/
brave|勇敢的|The brave firefighter saved the child.|/breɪv/
bread|面包|We bought some bread for breakfast.|/bred/
break|打破；休息|Let us take a short break.|/breɪk/
brief|简短的；简要介绍|He gave a brief account of the accident.|/briːf/
bright|明亮的；聪明的|The room is bright and clean.|/braɪt/
bring|带来；引起|Could you bring me the report?|/brɪŋ/
broad|宽的；广泛的|He has broad knowledge of history.|/brɔːd/
brother|兄弟|My brother is two years older than me.|/ˈbrʌðə(r)/
budget|预算|We need to keep within the budget.|/ˈbʌdʒɪt/
build|建造；建立|They plan to build a new bridge.|/bɪld/
bunch|束；群|She bought a bunch of flowers.|/bʌntʃ/
burden|负担；重担|The burden of work fell on him.|/ˈbɜːdn/
burn|燃烧；烧伤|The candle burned until midnight.|/bɜːn/
burst|爆发；爆裂|The balloon burst suddenly.|/bɜːst/
business|生意；事务|He runs a small business.|/ˈbɪznəs/
busy|忙碌的|I am busy preparing for the exam.|/ˈbɪzi/
buy|买|I want to buy a new dictionary.|/baɪ/
cable|电缆；缆车|The cable car goes up the mountain.|/ˈkeɪbl/
calm|平静的；使平静|Keep calm and think clearly.|/kɑːm/
campaign|运动；战役|They launched a campaign to protect the environment.|/kæmˈpeɪn/
campus|校园|The new library is in the center of campus.|/ˈkæmpəs/
can|能；可以；罐|Can you help me with this problem?|/kæn/
cancel|取消|We had to cancel the trip because of rain.|/ˈkænsl/
candidate|候选人；考生|Each candidate gave a short speech.|/ˈkændɪdət/
capable|有能力的|She is capable of solving the problem.|/ˈkeɪpəbl/
capital|首都；资本；大写|Beijing is the capital of China.|/ˈkæpɪtl/
captain|船长；队长|He is the captain of the football team.|/ˈkæptɪn/
care|关心；在意；照顾|I care about your feelings.|/keə(r)/
career|职业；事业|She has a successful career in teaching.|/kəˈrɪə(r)/
careful|仔细的；小心的|Be careful when crossing the street.|/ˈkeəfl/
carry|携带；搬运|Could you carry this box for me?|/ˈkæri/
case|情况；案例；箱子|In this case, we need more time.|/keɪs/
cash|现金|I paid for the book in cash.|/kæʃ/
cast|投掷；铸造；演员表|The movie has an excellent cast.|/kɑːst/
cat|猫|The cat is sleeping on the sofa.|/kæt/
catch|抓住；赶上；感染|We caught the last bus home.|/kætʃ/
cause|原因；导致|Smoking can cause serious illness.|/kɔːz/
caution|谨慎；警告|Use caution when handling chemicals.|/ˈkɔːʃn/
ceiling|天花板；上限|The ceiling is too low in this room.|/ˈsiːlɪŋ/
celebrate|庆祝|We celebrated her birthday with a party.|/ˈselɪbreɪt/
cell|细胞；电池；小房间|The scientist studied the cell under a microscope.|/sel/
center|中心|The town center is busy on weekends.|/ˈsentə(r)/
central|中心的；主要的|The central idea of the article is clear.|/ˈsentrəl/
century|世纪|This building dates back to the 19th century.|/ˈsentʃəri/
certain|确定的；某个|I am certain that he will come.|/ˈsɜːtn/
chain|链；连锁|They opened a chain of restaurants.|/tʃeɪn/
chair|椅子；主持|She took a chair by the window.|/tʃeə(r)/
challenge|挑战|Every challenge is a chance to grow.|/ˈtʃælɪndʒ/
champion|冠军|He became the champion of the competition.|/ˈtʃæmpiən/
chance|机会；可能性|This is your chance to succeed.|/tʃɑːns/
change|改变；零钱|The weather may change tomorrow.|/tʃeɪndʒ/
chapter|章节|We have finished the first chapter.|/ˈtʃæptə(r)/
character|性格；人物；字符|She has a strong character.|/ˈkærəktə(r)/
charge|收费；充电；指控|The hotel does not charge for breakfast.|/tʃɑːdʒ/
chase|追逐；追求|The dog chased the cat across the garden.|/tʃeɪs/
cheap|便宜的|This phone is cheap but useful.|/tʃiːp/
check|检查；核对|Please check your answers before handing in.|/tʃek/
cheer|欢呼；使高兴|The crowd cheered for the team.|/tʃɪə(r)/
chemical|化学的；化学品|The chemical factory is outside the city.|/ˈkemɪkl/
chief|主要的；首领|The chief reason is lack of time.|/tʃiːf/
child|孩子|The child is learning to read.|/tʃaɪld/
choice|选择|You have three choices for the project.|/tʃɔɪs/
choose|选择|I chose the blue one instead of the red.|/tʃuːz/
church|教堂|The old church is on the hill.|/tʃɜːtʃ/
circle|圆；圈子|The students sat in a circle.|/ˈsɜːkl/
citizen|公民；市民|Every citizen should obey the law.|/ˈsɪtɪzn/
city|城市|Shanghai is a large modern city.|/ˈsɪti/
civil|公民的；文明的；内政的|We should have a civil discussion.|/ˈsɪvl/
claim|声称；要求；索赔|He claimed that he was innocent.|/kleɪm/
class|班级；课；类别|Our class has thirty students.|/klɑːs/
classic|经典的；杰作|This novel is a classic of English literature.|/ˈklæsɪk/
classify|分类|We classify books by subject.|/ˈklæsɪfaɪ/
clean|干净的；打扫|Keep your room clean and tidy.|/kliːn/
clear|清楚的；清理|The instructions are clear to everyone.|/klɪə(r)/
clerk|职员；店员|The clerk helped me find the book.|/klɑːk/
clever|聪明的|She is a clever and hardworking student.|/ˈklevə(r)/
click|点击；咔哒声|Click the button to submit your answer.|/klɪk/
client|客户；委托人|The client asked for a quick reply.|/ˈklaɪənt/
climate|气候|The climate here is mild in winter.|/ˈklaɪmət/
climb|爬；攀登|They climbed the mountain at dawn.|/klaɪm/
clock|时钟|The clock on the wall stopped.|/klɒk/
close|关闭；近的|Please close the door behind you.|/kləʊz/
cloth|布；布料|This cloth is soft and comfortable.|/klɒθ/
cloud|云；云状物|Dark clouds are gathering overhead.|/klaʊd/
club|俱乐部；棍棒|He joined the English club last term.|/klʌb/
clue|线索；提示|The detective found an important clue.|/kluː/
coach|教练；长途汽车|The coach trained the team every day.|/kəʊtʃ/
coast|海岸|We drove along the coast for hours.|/kəʊst/
coat|外套；涂层|Put on your coat, it is cold outside.|/kəʊt/
code|代码；密码；法规|He writes code for a software company.|/kəʊd/
coffee|咖啡|A cup of coffee helps me stay awake.|/ˈkɒfi/
coin|硬币|He dropped a coin into the fountain.|/kɔɪn/
cold|冷的；感冒|It is cold in the morning.|/kəʊld/
collect|收集；领取|She collects stamps as a hobby.|/kəˈlekt/
college|学院；大学|He studies at a local college.|/ˈkɒlɪdʒ/
color|颜色|What color do you like best?|/ˈkʌlə(r)/
column|柱；专栏；列|She writes a column for the newspaper.|/ˈkɒləm/
combine|结合；联合|We combined theory with practice.|/kəmˈbaɪn/
come|来；到来|Come here and sit down.|/kʌm/
comfort|舒适；安慰|The soft chair gives real comfort.|/ˈkʌmfət/
command|命令；掌握|He has a good command of French.|/kəˈmɑːnd/
comment|评论；意见|Do you have any comments on my plan?|/ˈkɒment/
commercial|商业的；广告|This is a popular commercial product.|/kəˈmɜːʃl/
commit|犯（错）；承诺；投入|She committed herself to the project.|/kəˈmɪt/
common|常见的；共同的|This is a common mistake among students.|/ˈkɒmən/
communicate|交流；沟通|We communicate mainly by email.|/kəˈmjuːnɪkeɪt/
community|社区；群体|The community center offers free classes.|/kəˈmjuːnəti/
compare|比较|Compare the two plans before deciding.|/kəmˈpeə(r)/
compete|竞争；比赛|Small shops cannot compete with big chains.|/kəmˈpiːt/
complain|抱怨；投诉|He complained about the noisy room.|/kəmˈpleɪn/
complete|完成；完整的|Have you completed the assignment?|/kəmˈpliːt/
complex|复杂的|This is a complex problem.|/ˈkɒmpleks/
component|组成部分；组件|The engine has many components.|/kəmˈpəʊnənt/
compose|组成；创作|The committee is composed of ten members.|/kəmˈpəʊz/
comprehensive|全面的；综合的|The report gives a comprehensive overview.|/ˌkɒmprɪˈhensɪv/
compromise|妥协；折中|Both sides had to compromise.|/ˈkɒmprəmaɪz/
concentrate|集中；专注|I cannot concentrate with so much noise.|/ˈkɒnsntreɪt/
concept|概念；观念|The concept is difficult for beginners.|/ˈkɒnsept/
concern|关心；担忧；涉及|I am concerned about his safety.|/kənˈsɜːn/
conclude|得出结论；结束|We concluded that the plan was workable.|/kənˈkluːd/
condition|条件；状况|The car is in good condition.|/kənˈdɪʃn/
conduct|进行；实施；行为|They conducted a survey last month.|/kənˈdʌkt/
confident|自信的|You should be confident when speaking English.|/ˈkɒnfɪdənt/
confirm|确认；证实|Please confirm your booking by email.|/kənˈfɜːm/
conflict|冲突；抵触|There is a conflict between the two reports.|/ˈkɒnflɪkt/
confuse|使困惑|The long explanation confused the students.|/kənˈfjuːz/
congratulate|祝贺|We congratulated her on winning the prize.|/kənˈɡrætʃuleɪt/
connect|连接；联系|This wire connects the two machines.|/kəˈnekt/
conquer|征服；克服|He conquered his fear of speaking.|/ˈkɒŋkə(r)/
consider|考虑；认为|We should consider the cost carefully.|/kənˈsɪdə(r)/
constant|不断的；恒定的|The machine needs constant repair.|/ˈkɒnstənt/
construct|建造；构建|They plan to construct a new road.|/kənˈstrʌkt/
consult|咨询；查阅|Consult the dictionary if you are unsure.|/kənˈsʌlt/
consume|消耗；消费|This car consumes a lot of fuel.|/kənˈsjuːm/
contact|联系；接触|Please contact me if you need help.|/ˈkɒntækt/
contain|包含；容纳|The box contains old photographs.|/kənˈteɪn/
content|内容；满意的|I am content with the result.|/ˈkɒntent/
contest|比赛；竞赛|She entered the English speech contest.|/ˈkɒntest/
context|上下文；语境|Guess the meaning from the context.|/ˈkɒntekst/
continue|继续|Please continue reading the passage.|/kənˈtɪnjuː/
contract|合同；收缩|They signed a contract yesterday.|/ˈkɒntrækt/
contrast|对比；对照|The two colours form a sharp contrast.|/ˈkɒntrɑːst/
contribute|贡献；促成|Everyone contributed to the project.|/kənˈtrɪbjuːt/
control|控制；管理|He could not control his excitement.|/kənˈtrəʊl/
convenient|方便的；便利的|Online shopping is very convenient.|/kənˈviːniənt/
conversation|对话；交谈|We had a long conversation about the plan.|/ˌkɒnvəˈseɪʃn/
convince|说服；使确信|I convinced him to join our team.|/kənˈvɪns/
cooperate|合作；配合|The two departments cooperate closely.|/kəʊˈɒpəreɪt/
cope|应对；处理|She can cope with pressure well.|/kəʊp/
copy|复制；抄写；副本|Please make a copy of this document.|/ˈkɒpi/
correct|正确的；改正|Please correct the mistakes in your essay.|/kəˈrekt/
cost|花费；成本|The trip cost me a lot of money.|/kɒst/
courage|勇气|It takes courage to admit a mistake.|/ˈkʌrɪdʒ/
course|课程；过程；路线|I am taking an English course this term.|/kɔːs/
court|法庭；球场|The case will be heard in court.|/kɔːt/
cover|覆盖；报道；封面|The snow covered the whole village.|/ˈkʌvə(r)/
crash|碰撞；崩溃|The car crashed into a tree.|/kræʃ/
create|创造；创建|The company created many new jobs.|/kriˈeɪt/
creative|有创造力的|She is a creative designer.|/kriˈeɪtɪv/
credit|学分；信用；赞扬|He earned three credits for the course.|/ˈkredɪt/
crime|犯罪；罪行|The police solved the crime quickly.|/kraɪm/
crisis|危机|The company faced a financial crisis.|/ˈkraɪsɪs/
critical|关键的；批判的|This is a critical moment for the team.|/ˈkrɪtɪkl/
criticize|批评|Do not criticize others unfairly.|/ˈkrɪtɪsaɪz/
crop|农作物；收成|Farmers harvest the crops in autumn.|/krɒp/
cross|穿过；十字|Be careful when you cross the road.|/krɒs/
crowd|人群；拥挤|A crowd gathered in the square.|/kraʊd/
crucial|至关重要的|Timing is crucial to the plan's success.|/ˈkruːʃl/
cruel|残忍的|The ruler was cruel to his people.|/ˈkruːəl/
crush|压碎；迷恋|The machine crushes the stones.|/krʌʃ/
culture|文化|Understanding different cultures helps us communicate better.|/ˈkʌltʃə(r)/
curious|好奇的|Children are curious about the world.|/ˈkjʊəriəs/
current|当前的；水流|The current situation is complicated.|/ˈkʌrənt/
curve|曲线；弯曲|The graph shows a rising curve.|/kɜːv/
custom|习俗；习惯|It is a local custom to drink tea.|/ˈkʌstəm/
customer|顾客|The shop treats its customers well.|/ˈkʌstəmə(r)/
damage|损害；损坏|The storm caused serious damage.|/ˈdæmɪdʒ/
danger|危险|There is a danger of flooding.|/ˈdeɪndʒə(r)/
dare|敢；敢于|I dare not ask him directly.|/deə(r)/
dark|黑暗的；深色|The room was dark and quiet.|/dɑːk/
data|数据|We collected a lot of data for the study.|/ˈdeɪtə/
date|日期；约会|What is the date today?|/deɪt/
daughter|女儿|Their daughter is a doctor.|/ˈdɔːtə(r)/
day|天；日子|It has rained all day.|/deɪ/
dead|死的；无生命的|The plant is dead because of no water.|/ded/
deal|处理；交易|How do you deal with stress?|/diːl/
death|死亡|His death was a great loss.|/deθ/
debate|辩论；讨论|We had a debate about the policy.|/dɪˈbeɪt/
debt|债务|He is in debt to the bank.|/det/
decade|十年|The city changed a lot in the last decade.|/ˈdekeɪd/
decide|决定|We decided to leave early.|/dɪˈsaɪd/
decision|决定|It is a wise decision to start learning English early.|/dɪˈsɪʒn/
declare|宣布；声明|They declared war in 1914.|/dɪˈkleə(r)/
decline|下降；婉拒|Sales declined sharply last month.|/dɪˈklaɪn/
decorate|装饰|We decorated the room with flowers.|/ˈdekəreɪt/
decrease|减少|The number of students decreased.|/dɪˈkriːs/
deep|深的；深深地|The lake is very deep here.|/diːp/
defeat|击败；失败|Our team defeated theirs in the final.|/dɪˈfiːt/
defend|保卫；辩护|The soldiers defended the city bravely.|/dɪˈfend/
define|定义；界定|It is hard to define happiness.|/dɪˈfaɪn/
definitely|肯定地；明确地|I will definitely be there.|/ˈdefɪnətli/
degree|学位；程度；度|She has a degree in English.|/dɪˈɡriː/
delay|延迟；耽搁|The flight was delayed by fog.|/dɪˈleɪ/
deliver|递送；发表|The package was delivered this morning.|/dɪˈlɪvə(r)/
demand|要求；需求|Demand for the product is high.|/dɪˈmɑːnd/
demonstrate|演示；证明|He demonstrated how the machine works.|/ˈdemənstreɪt/
deny|否认；拒绝|She denied breaking the vase.|/dɪˈnaɪ/
depend|依靠；取决于|It depends on the weather.|/dɪˈpend/
deposit|存款；押金；沉积|He made a deposit in the bank.|/dɪˈpɒzɪt/
depress|使沮丧；使萧条|The rainy weather depressed her.|/dɪˈpres/
depth|深度|The depth of the water is unknown.|/depθ/
describe|描述|Can you describe the man you saw?|/dɪˈskraɪb/
desert|沙漠；抛弃|The desert is hot and dry.|/ˈdezət/
deserve|应得；值得|You deserve a rest after all this work.|/dɪˈzɜːv/
design|设计|She designed a beautiful poster.|/dɪˈzaɪn/
desire|渴望；欲望|He has a strong desire to succeed.|/dɪˈzaɪə(r)/
desk|书桌|My books are on the desk.|/desk/
despair|绝望|He never gave way to despair.|/dɪˈspeə(r)/
destroy|破坏；毁灭|The fire destroyed the old building.|/dɪˈstrɔɪ/
detail|细节|Please read the details carefully.|/ˈdiːteɪl/
detect|发现；察觉|The device detects smoke automatically.|/dɪˈtekt/
determine|决定；确定|We must determine the cause.|/dɪˈtɜːmɪn/
develop|发展；开发；培养|She developed an interest in music.|/dɪˈveləp/
device|装置；设备|This device saves a lot of time.|/dɪˈvaɪs/
devote|奉献；致力于|He devoted his life to education.|/dɪˈvəʊt/
diamond|钻石；菱形|The ring has a bright diamond.|/ˈdaɪəmənd/
dictation|听写|We had a dictation in English class.|/dɪkˈteɪʃn/
dictionary|词典|Look up the word in the dictionary.|/ˈdɪkʃənri/
die|死；死亡|The flowers died without water.|/daɪ/
differ|不同；相异|Opinions differ on this issue.|/ˈdɪfə(r)/
different|不同的|We have different ideas about the plan.|/ˈdɪfrənt/
difficult|困难的|This question is difficult to answer.|/ˈdɪfɪkəlt/
dig|挖；挖掘|They dug a hole in the garden.|/dɪɡ/
dignity|尊严|He kept his dignity in difficult times.|/ˈdɪɡnəti/
dilemma|困境；两难|She faced a difficult dilemma.|/dɪˈlemə/
diligent|勤奋的|He is a diligent student.|/ˈdɪlɪdʒənt/
dimension|维度；尺寸|We considered every dimension of the issue.|/daɪˈmenʃn/
dinner|晚餐|We had dinner at seven.|/ˈdɪnə(r)/
direct|直接的；指导|Can you give me direct instructions?|/dəˈrekt/
direction|方向；说明|The wind changed direction.|/dəˈrekʃn/
director|导演；主管|The director won an award.|/dəˈrektə(r)/
dirty|脏的|Your shoes are dirty after the walk.|/ˈdɜːti/
disappoint|使失望|The result disappointed the team.|/ˌdɪsəˈpɔɪnt/
disaster|灾难|The earthquake was a terrible disaster.|/dɪˈzɑːstə(r)/
discipline|纪律；学科|Good discipline is important in class.|/ˈdɪsəplɪn/
discover|发现|Scientists discovered a new species.|/dɪˈskʌvə(r)/
discuss|讨论|Let us discuss the plan in detail.|/dɪˈskʌs/
disease|疾病|Smoking causes many diseases.|/dɪˈziːz/
dismiss|解雇；驳回；解散|The case was dismissed by the court.|/dɪsˈmɪs/
disorder|混乱；失调|The room was in complete disorder.|/dɪsˈɔːdə(r)/
display|展示；显示|The products are displayed in the window.|/dɪˈspleɪ/
dispose|处理；处置|We must dispose of the waste properly.|/dɪˈspəʊz/
distance|距离；远方|The distance between the two cities is 100 km.|/ˈdɪstəns/
distinct|明显不同的；清晰的|The two words have distinct meanings.|/dɪˈstɪŋkt/
distinguish|区分；辨别|Children must learn to distinguish right from wrong.|/dɪˈstɪŋɡwɪʃ/
distribute|分发；分布|The teacher distributed the papers.|/dɪˈstrɪbjuːt/
district|地区；行政区|He lives in the western district.|/ˈdɪstrɪkt/
disturb|打扰；扰乱|Do not disturb me while I am working.|/dɪˈstɜːb/
diverse|多样的；不同的|The city has a diverse population.|/daɪˈvɜːs/
divide|分开；划分|The teacher divided us into four groups.|/dɪˈvaɪd/
divorce|离婚|They got divorced last year.|/dɪˈvɔːs/
document|文件；文档|Please read the document carefully.|/ˈdɒkjumənt/
domestic|国内的；家庭的|The country's domestic trade is growing.|/dəˈmestɪk/
dominant|占主导地位的|English is the dominant language here.|/ˈdɒmɪnənt/
donate|捐赠|He donated money to the school.|/dəˈneɪt/
door|门|Please close the door quietly.|/dɔː(r)/
double|双的；两倍|We need a double room for two nights.|/ˈdʌbl/
doubt|怀疑；疑惑|I have no doubt about his ability.|/daʊt/
down|向下；沿着|He walked down the stairs slowly.|/daʊn/
download|下载|I downloaded the app to my phone.|/ˌdaʊnˈləʊd/
draft|草稿；草案|She wrote a draft of the report.|/drɑːft/
drag|拖；拽|He dragged the heavy box upstairs.|/dræɡ/
drama|戏剧；戏剧性事件|She is interested in modern drama.|/ˈdrɑːmə/
draw|画；吸引；平局|He drew a picture of his house.|/drɔː/
dream|梦想；做梦|Her dream is to travel around the world.|/driːm/
dress|穿衣；连衣裙|She dressed warmly for the cold day.|/dres/
drift|漂流；漂移|The boat drifted out to sea.|/drɪft/
drink|喝；饮料|Drink more water in hot weather.|/drɪŋk/
drive|驾驶；驱动|He drives to work every day.|/draɪv/
drop|落下；下降；滴|Prices dropped sharply last week.|/drɒp/
dry|干燥的；擦干|The clothes are dry now.|/draɪ/
due|到期的；由于；预期的|The report is due on Friday.|/djuː/
dull|枯燥的；迟钝的|The lecture was dull and long.|/dʌl/
during|在……期间|He fell asleep during the film.|/ˈdjʊərɪŋ/
duty|责任；义务；税|It is my duty to help you.|/ˈdjuːti/
eager|渴望的；热切的|She is eager to learn new things.|/ˈiːɡə(r)/
early|早的；早期|We arrived early for the meeting.|/ˈɜːli/
earn|赚得；赢得|He earns a living by teaching.|/ɜːn/
earth|地球；土地|We should protect the earth.|/ɜːθ/
ease|轻松；减轻|The medicine eased the pain.|/iːz/
easily|容易地|He solved the problem easily.|/ˈiːzəli/
east|东方；向东|The sun rises in the east.|/iːst/
easy|容易的；舒适的|This question is quite easy.|/ˈiːzi/
eat|吃|We eat breakfast at seven.|/iːt/
economic|经济的|The country faces economic problems.|/ˌiːkəˈnɒmɪk/
economy|经济；节约|The economy is growing steadily.|/ɪˈkɒnəmi/
edge|边缘；优势|Stand at the edge of the platform.|/edʒ/
edit|编辑；剪辑|She edits the school newspaper.|/ˈedɪt/
educate|教育|School educates children for the future.|/ˈedjukeɪt/
education|教育|Education changes a person's life.|/ˌedjuˈkeɪʃn/
effect|效果；影响|The new rule had a good effect.|/ɪˈfekt/
efficient|高效的|She is an efficient worker.|/ɪˈfɪʃnt/
effort|努力|Success requires constant effort.|/ˈefət/
either|两者之一；也|You can choose either answer.|/ˈaɪðə(r)/
elder|年长的；长辈|Respect your elders.|/ˈeldə(r)/
elect|选举；选择|They elected him chairman.|/ɪˈlekt/
electric|电的；带电的|This is an electric car.|/ɪˈlektrɪk/
element|元素；要素|Water contains two elements.|/ˈelɪmənt/
eliminate|消除；淘汰|We must eliminate the errors.|/ɪˈlɪmɪneɪt/
else|别的；其他|Is there anything else you need?|/els/
embrace|拥抱；欣然接受|She embraced the new challenge.|/ɪmˈbreɪs/
emerge|出现；浮现|The truth emerged at last.|/iˈmɜːdʒ/
emotion|情感；情绪|He had mixed emotions about leaving.|/ɪˈməʊʃn/
emphasize|强调|The teacher emphasized the key point.|/ˈemfəsaɪz/
employ|雇用；使用|The company employs 200 people.|/ɪmˈplɔɪ/
empty|空的；空虚的|The box is empty.|/ˈempti/
enable|使能够|The scholarship enabled him to study abroad.|/ɪˈneɪbl/
encounter|遭遇；相遇|We encountered many difficulties.|/ɪnˈkaʊntə(r)/
encourage|鼓励|My teacher encouraged me to try again.|/ɪnˈkʌrɪdʒ/
end|结束；末端|The film ended happily.|/end/
endure|忍受；持续|They endured great hardship.|/ɪnˈdjʊə(r)/
energy|能量；精力|Young people have lots of energy.|/ˈenədʒi/
enforce|执行；强制|The rules must be enforced.|/ɪnˈfɔːs/
engage|参与；从事；订婚|She is engaged in research.|/ɪnˈɡeɪdʒ/
engine|发动机|The car engine needs repair.|/ˈendʒɪn/
english|英语|English is an international language.|/ˈɪŋɡlɪʃ/
enjoy|享受；喜爱|I enjoy reading in my free time.|/ɪnˈdʒɔɪ/
enough|足够的|We have enough time to finish.|/ɪˈnʌf/
enquire|询问；调查|I enquired about the train times.|/ɪnˈkwaɪə(r)/
ensure|确保|Please ensure the door is locked.|/ɪnˈʃʊə(r)/
enter|进入；参加|He entered the room quietly.|/ˈentə(r)/
entire|整个的；完全的|The entire family came to the party.|/ɪnˈtaɪə(r)/
entrance|入口；入学|The entrance to the park is free.|/ˈentrəns/
environment|环境|We should protect the environment for future generations.|/ɪnˈvaɪrənmənt/
equal|平等的；相等的|All students are equal before the law.|/ˈiːkwəl/
equip|装备；配备|The lab is equipped with computers.|/ɪˈkwɪp/
escape|逃跑；避开|The prisoner escaped from jail.|/ɪˈskeɪp/
especially|尤其；特别|I like fruit, especially apples.|/ɪˈspeʃəli/
essential|必要的；本质的|Water is essential to life.|/ɪˈsenʃl/
establish|建立；确立|The school was established in 1900.|/ɪˈstæblɪʃ/
estimate|估计；估算|We estimate the cost at 500 dollars.|/ˈestɪmeɪt/
even|甚至；即使|Even children can understand it.|/ˈiːvn/
evening|傍晚；晚上|We watched TV in the evening.|/ˈiːvnɪŋ/
event|事件；比赛项目|The sports event was a great success.|/ɪˈvent/
ever|曾经；无论何时|Have you ever been to London?|/ˈevə(r)/
every|每个；所有的|Every student must attend the class.|/ˈevri/
evidence|证据；证明|There is strong evidence for the theory.|/ˈevɪdəns/
exact|确切的；精确的|What is the exact time now?|/ɪɡˈzækt/
examine|检查；考试|The doctor examined the patient.|/ɪɡˈzæmɪn/
example|例子；榜样|Let me give you an example.|/ɪɡˈzɑːmpl/
exceed|超过；超越|The cost exceeded our budget.|/ɪkˈsiːd/
excellent|优秀的；极好的|She did an excellent job.|/ˈeksələnt/
except|除……之外|Everyone is here except Tom.|/ɪkˈsept/
exchange|交换；交流|We exchanged ideas after the meeting.|/ɪksˈtʃeɪndʒ/
excite|使兴奋；刺激|The news excited the whole class.|/ɪkˈsaɪt/
exclude|排除；不包括|We excluded the old data.|/ɪkˈskluːd/
excuse|原谅；借口|Please excuse my late reply.|/ɪkˈskjuːz/
exercise|练习；锻炼；习题|Regular exercise keeps you healthy.|/ˈeksəsaɪz/
exhibit|展览；展示|His paintings are exhibited in the museum.|/ɪɡˈzɪbɪt/
exist|存在|Do aliens exist on other planets?|/ɪɡˈzɪst/
exit|出口；退出|Where is the nearest exit?|/ˈeksɪt/
expand|扩大；膨胀|The company plans to expand abroad.|/ɪkˈspænd/
expect|期待；预料|I expect to hear from you soon.|/ɪkˈspekt/
expense|费用；开支|The trip was at my own expense.|/ɪkˈspens/
experience|经验；经历|Working in the team was a valuable experience for me.|/ɪkˈspɪəriəns/
experiment|实验|We did an experiment in the lab.|/ɪkˈsperɪmənt/
explain|解释；说明|Can you explain this rule again?|/ɪkˈspleɪn/
explore|探索；探究|Scientists explore the deep ocean.|/ɪkˈsplɔː(r)/
export|出口；输出|The country exports a lot of tea.|/ɪkˈspɔːt/
expose|暴露；揭露|Do not expose your skin to the sun too long.|/ɪkˈspəʊz/
express|表达；快递|I cannot express how grateful I am.|/ɪkˈspres/
extend|延伸；扩展|We extended the deadline by a week.|/ɪkˈstend/
external|外部的；外来的|The report includes external factors.|/ɪkˈstɜːnl/
extra|额外的；附加的|You need extra time for this task.|/ˈekstrə/
extreme|极端的；极度|The weather is extremely cold.|/ɪkˈstriːm/
face|脸；面对|She faced the difficulty bravely.|/feɪs/
factor|因素；要素|Cost is an important factor.|/ˈfæktə(r)/
fail|失败；不及格|Do not be afraid to fail.|/feɪl/
fair|公平的；公正的|The judge made a fair decision.|/feə(r)/
faith|信念；信任|She has faith in her own ability.|/feɪθ/
fall|落下；跌倒；秋天|Leaves fall in autumn.|/fɔːl/
false|错误的；假的|The statement is false.|/fɔːls/
familiar|熟悉的|I am familiar with this software.|/fəˈmɪliə(r)/
famous|著名的|The city is famous for its food.|/ˈfeɪməs/
fancy|花哨的；想象|That is a fancy restaurant.|/ˈfænsi/
far|远的；遥远|Pronunciation is far from perfect.|/fɑː(r)/
fast|快的；迅速地|He runs very fast.|/fɑːst/
fat|脂肪；肥胖的|Too much fat is bad for health.|/fæt/
fault| faults|It is not my fault that we were late.|/fɔːlt/
favor|恩惠；支持|Could you do me a favor?|/ˈfeɪvə(r)/
fear|害怕；恐惧|He has a fear of heights.|/fɪə(r)/
feature|特征；特色|The phone has a useful feature.|/ˈfiːtʃə(r)/
fee|费用；酬金|There is no entry fee.|/fiː/
feed|喂养；提供|We fed the birds in the park.|/fiːd/
feel|感觉；摸|I feel confident about the exam.|/fiːl/
fellow|同伴；家伙|His fellow students helped him.|/ˈfeləʊ/
female|女性的；雌性|The female students sit in front.|/ˈfiːmeɪl/
fence|栅栏；篱笆|He built a fence around the garden.|/fens/
festival|节日|The Spring Festival is important in China.|/ˈfestɪvl/
few|很少的；几乎没有|A few students were absent.|/fjuː/
field|领域；田地|She works in the field of medicine.|/fiːld/
fierce|激烈的；凶猛的|The competition is fierce.|/fɪəs/
fight|战斗；斗争|They fought for their freedom.|/faɪt/
figure|数字；人物；认为|The figure is hard to believe.|/ˈfɪɡə(r)/
file|文件；档案|Please submit the file before Friday.|/faɪl/
fill|填满；填写|Fill in your name here.|/fɪl/
film|电影；胶片|We watched a film last night.|/fɪlm/
final|最终的；决赛|The final exam is next week.|/ˈfaɪnl/
finance|财政；金融|She studies finance at university.|/ˈfaɪnæns/
find|找到；发现|I cannot find my keys.|/faɪnd/
fine|好的；罚款|Everything is fine, thank you.|/faɪn/
finish|完成；结束|Have you finished your homework?|/ˈfɪnɪʃ/
firm|公司；坚定的|He works for a law firm.|/fɜːm/
fit|适合；健康的|This coat fits me well.|/fɪt/
fix|修理；固定|Can you fix the broken chair?|/fɪks/
flag|旗帜；标记|A red flag was raised.|/flæɡ/
flat|平坦的；公寓|The road is flat and wide.|/flæt/
flavor|味道；风味|This ice cream has a new flavor.|/ˈfleɪvə(r)/
flee|逃跑；逃离|The villagers fled from the flood.|/fliː/
flexible|灵活的；柔韧的|We need a flexible schedule.|/ˈfleksəbl/
flight|飞行；航班|The flight was cancelled.|/flaɪt/
floor|地板；楼层|We live on the third floor.|/flɔː(r)/
flour|面粉|We need flour to make bread.|/ˈflaʊə(r)/
flow|流动；流量|The river flows to the sea.|/fləʊ/
flower|花|She planted flowers in the garden.|/ˈflaʊə(r)/
fluent|流利的|He is fluent in English and French.|/ˈfluːənt/
fly|飞；飞行|Birds fly south in winter.|/flaɪ/
focus|集中；焦点|Focus on the most important task.|/ˈfəʊkəs/
fog|雾|The fog made driving difficult.|/fɒɡ/
fold|折叠|She folded the letter carefully.|/fəʊld/
follow|跟随；遵循|Please follow the instructions.|/ˈfɒləʊ/
food|食物|The food here is delicious.|/fuːd/
fool|傻瓜；愚弄|Do not fool yourself.|/fuːl/
foot|脚；英尺|He hurt his foot playing football.|/fʊt/
force|力量；强迫|The wind force was strong.|/fɔːs/
foreign|外国的|She learns two foreign languages.|/ˈfɒrən/
forest|森林|We walked through the forest.|/ˈfɒrɪst/
forget|忘记|Do not forget to bring your book.|/fəˈɡet/
form|形式；表格；形成|Please fill in this form.|/fɔːm/
formal|正式的|Formal clothes are required.|/ˈfɔːml/
former|以前的；前者|In the former case, we save time.|/ˈfɔːmə(r)/
fortune|财富；运气|He made a fortune in business.|/ˈfɔːtʃuːn/
forward|向前；转发|Please forward the email to me.|/ˈfɔːwəd/
foundation|基础；基金会|The course builds a solid foundation.|/faʊnˈdeɪʃn/
frame|框架；画框|The photo is in a silver frame.|/freɪm/
free|自由的；免费的|You are free to choose.|/friː/
freedom|自由|Freedom of speech is important.|/ˈfriːdəm/
freeze|冻结；结冰|Water freezes at zero degrees.|/friːz/
frequent|频繁的|He is a frequent visitor here.|/ˈfriːkwənt/
fresh|新鲜的|The bread is fresh from the oven.|/freʃ/
friend|朋友|A good friend always supports you when you are in trouble.|/frend/
friendly|友好的|The locals are very friendly.|/ˈfrendli/
frighten|使害怕|The loud noise frightened the baby.|/ˈfraɪtn/
front|前面；前线的|There is a garden in front of the house.|/frʌnt/
fruit|水果|Fruit is good for your health.|/fruːt/
frustrate|使沮丧|The delay frustrated the passengers.|/frʌˈstreɪt/
fuel|燃料|The car uses less fuel now.|/ˈfjuːəl/
full|满的；完整的|The room is full of people.|/fʊl/
fun|乐趣；有趣的|We had fun at the beach.|/fʌn/
function|功能；作用|This button has a special function.|/ˈfʌŋkʃn/
fund|资金；基金|The school raised funds for the library.|/fʌnd/
fundamental|基本的；根本的|Reading is fundamental to learning.|/ˌfʌndəˈmentl/
funny|滑稽的；有趣的|The story is really funny.|/ˈfʌni/
gain|获得；增加|She gained a lot of experience.|/ɡeɪn/
game|游戏；比赛；一局|The children played a game in the park.|/ɡeɪm/
gap|缺口；差距|There is a gap between theory and practice.|/ɡæp/
garage|车库|He parked the car in the garage.|/ˈɡærɑːdʒ/
gather|聚集；收集|A crowd gathered in the square.|/ˈɡæðə(r)/
general|一般的；总的|In general, the plan is workable.|/ˈdʒenrəl/
generate|产生；生成|The machine generates electricity.|/ˈdʒenəreɪt/
generous|慷慨的|He is generous with his time.|/ˈdʒenərəs/
gentle|温柔的；轻柔的|She has a gentle voice.|/ˈdʒentl/
genuine|真正的；真诚的|He showed genuine interest in the topic.|/ˈdʒenjuɪn/
gesture|手势；姿态|He made a gesture of friendship.|/ˈdʒestʃə(r)/
get|得到；变得|I get up at six every morning.|/ɡet/
giant|巨大的；巨人|There is a giant screen in the hall.|/ˈdʒaɪənt/
gift|礼物；天赋|She has a gift for music.|/ɡɪft/
glad|高兴的|I am glad to hear the good news.|/ɡlæd/
glance|一瞥|He took a glance at the clock.|/ɡlɑːns/
glass|玻璃；玻璃杯|Be careful with the glass.|/ɡlɑːs/
global|全球的|The company has global offices.|/ˈɡləʊbl/
glorious|光荣的；壮丽的|The sunrise was glorious.|/ˈɡlɔːriəs/
goal|目标；球门|Her goal is to pass the exam.|/ɡəʊl/
gold|金；金色的|The ring is made of gold.|/ɡəʊld/
good|好的|She is a good teacher.|/ɡʊd/
govern|统治；管理|The council governs the city.|/ˈɡʌvn/
government|政府|The government announced new rules.|/ˈɡʌvənmənt/
grab|抓住；抢夺|He grabbed my arm tightly.|/ɡræb/
grade|年级；分数；等级|She is in her second year of college.|/ɡreɪd/
gradually|逐渐地|The weather gradually improved.|/ˈɡrædʒuəli/
graduate|毕业；毕业生|He graduated from Peking University.|/ˈɡrædʒueɪt/
grain|谷物；颗粒|Farmers store grain after harvest.|/ɡreɪn/
grand|宏伟的；盛大的|The hotel has a grand hall.|/ɡrænd/
grant|授予；允许；助学金|She was granted a scholarship.|/ɡrɑːnt/
grass|草；草地|Children played on the grass.|/ɡrɑːs/
grateful|感激的|I am grateful for your support.|/ˈɡreɪtfl/
great|伟大的；极好的|It was a great success.|/ɡreɪt/
green|绿色的|The leaves turn green in spring.|/ɡriːn/
greet|问候；迎接|She greeted me with a smile.|/ɡriːt/
grey|灰色的|The sky is grey today.|/ɡreɪ/
grow|生长；增长| plants grow well in spring.|/ɡrəʊ/
guarantee|保证；担保|We guarantee the quality of the product.|/ˌɡærənˈtiː/
guard|守卫；防范|The guard checked our passes.|/ɡɑːd/
guess|猜测|Can you guess the answer?|/ɡes/
guest|客人|We invited two guests to dinner.|/ɡest/
guide|指导；向导|The guide showed us around the city.|/ɡaɪd/
guilt|内疚；罪|He felt guilt about the mistake.|/ɡɪlt/
habit|习惯|Reading is a good habit.|/ˈhæbɪt/
hair|头发|She has long black hair.|/heə(r)/
half|一半|I spent half the money.|/hɑːf/
hall|大厅；走廊|The meeting is in the main hall.|/hɔːl/
hand|手；递交|Please hand me the book.|/hænd/
handle|处理；把手|She handles pressure well.|/ˈhændl/
hang|悬挂；垂下|A picture hangs on the wall.|/hæŋ/
happen|发生|What happened yesterday?|/ˈhæpən/
happy|快乐的|I am happy with the result.|/ˈhæpi/
hard|困难的；努力地；硬的|He works hard every day.|/hɑːd/
hardly|几乎不|I hardly have time to rest.|/ˈhɑːdli/
harm|伤害|Smoking does harm to your health.|/hɑːm/
harmony|和谐|We live in harmony with nature.|/ˈhɑːməni/
hate|憎恨；讨厌|I hate getting up early.|/heɪt/
have|有；让|I have two brothers.|/hæv/
head|头；领导；前往|She is the head of the department.|/hed/
health|健康|Health is more important than wealth.|/helθ/
hear|听见|I cannot hear you clearly.|/hɪə(r)/
heart|心脏；内心|She has a kind heart.|/hɑːt/
heat|热；加热|The heat in summer is intense.|/hiːt/
heavy|重的；大量的|This box is too heavy for me.|/ˈhevi/
height|高度|What is your height?|/haɪt/
hell|地狱|The noise was hell.|/hel/
hello|你好|She said hello to her neighbour.|/həˈləʊ/
help|帮助|Can you help me with the box?|/help/
helpful|有帮助的|Your advice was very helpful.|/ˈhelpfl/
hesitate|犹豫|Do not hesitate to ask questions.|/ˈhezɪteɪt/
hide|隐藏|He hid the key under the mat.|/haɪd/
high|高的|The mountain is very high.|/haɪ/
highlight|强调；亮点|The report highlights the main risks.|/ˈhaɪlaɪt/
hill|小山|We climbed the hill together.|/hɪl/
hire|雇用；租用|They hired a car for the trip.|/ˈhaɪə(r)/
history|历史|China has a long history.|/ˈhɪstri/
hit|击打；命中|The ball hit the window.|/hɪt/
hold|握住；举行；保持|The meeting will hold tomorrow.|/həʊld/
hole|洞；孔|There is a hole in my sock.|/həʊl/
holiday|假期|We went abroad for the holiday.|/ˈhɒlədeɪ/
home|家；回家|I go home after work.|/həʊm/
honest|诚实的|An honest person tells the truth.|/ˈɒnɪst/
honey|蜂蜜|Bees make honey.|/ˈhʌni/
honor|荣誉；尊敬|It is an honor to meet you.|/ˈɒnə(r)/
hope|希望|I hope you feel better soon.|/həʊp/
horizon|地平线；眼界|Travel broadens your horizons.|/həˈraɪzn/
horrible|可怕的；糟糕的|The movie was horrible.|/ˈhɒrəbl/
hospital|医院|He was taken to hospital.|/ˈhɒspɪtl/
host|主人；主办|Beijing hosted the Olympic Games.|/həʊst/
hot|热的|It is hot in summer.|/hɒt/
hotel|旅馆|We stayed in a small hotel.|/həʊˈtel/
hour|小时|I studied for two hours.|/ˈaʊə(r)/
house|房子|They live in a big house.|/haʊs/
however|然而|It is hard; however, we will try.|/haʊˈevə(r)/
huge|巨大的|The project needs a huge budget.|/hjuːdʒ/
human|人类；人的|Human beings need water.|/ˈhjuːmən/
humble|谦逊的|He is humble about his success.|/ˈhʌmbl/
humor|幽默|She has a good sense of humor.|/ˈhjuːmə(r)/
hundred|一百|There are a hundred students.|/ˈhʌndrəd/
hunger|饥饿|Hunger drove him to steal food.|/ˈhʌŋɡə(r)/
hurry|匆忙|Do not hurry; take your time.|/ˈhʌri/
hurt|伤害；疼痛|My leg hurts.|/hɜːt/
husband|丈夫|Her husband is a teacher.|/ˈhʌzbənd/
idea|想法；主意|That is a great idea.|/aɪˈdɪə/
identical|完全相同的|The two drawings are identical.|/aɪˈdentɪkl/
identify|识别；确认|Can you identify the problem?|/aɪˈdentɪfaɪ/
idle|闲置的；懒惰的|The machine has been idle for hours.|/ˈaɪdl/
ignore|忽视|Do not ignore the warning signs.|/ɪɡˈnɔː(r)/
ill|生病的|She is ill and stays at home.|/ɪl/
illegal|非法的|It is illegal to drive after drinking.|/ɪˈliːɡl/
illness|疾病|He recovered from a serious illness.|/ˈɪlnəs/
imagine|想象|Imagine living on the moon.|/ɪˈmædʒɪn/
imitate|模仿|Children imitate their parents.|/ˈɪmɪteɪt/
immediate|立即的|We need immediate action.|/ɪˈmiːdiət/
impact|影响；冲击|The policy had a big impact.|/ˈɪmpækt/
impatient|不耐烦的|He is impatient with slow people.|/ɪmˈpeɪʃnt/
implement|实施；执行|The school implemented new rules.|/ˈɪmplɪment/
import|进口|The country imports oil.|/ɪmˈpɔːt/
importance|重要性|He stressed the importance of teamwork.|/ɪmˈpɔːtns/
important|重要的|It is important to keep a balance between work and rest.|/ɪmˈpɔːtnt/
impossible|不可能的|Nothing is impossible if you try.|/ɪmˈpɒsəbl/
impress|使印象深刻|The scene impressed us deeply.|/ɪmˈpres/
improve|改进；提高|Reading every day can improve your English quickly.|/ɪmˈpruːv/
include|包括|The price includes breakfast.|/ɪnˈkluːd/
income|收入|Her income has increased.|/ˈɪnkʌm/
increase|增加|The population increased rapidly.|/ɪnˈkriːs/
indeed|确实；实在|He is indeed a great writer.|/ɪnˈdiːd/
independent|独立的|She is an independent thinker.|/ˌɪndɪˈpendənt/
indicate|表明；指出|The survey indicates a clear trend.|/ˈɪndɪkeɪt/
individual|个人；个体的|Each individual has different needs.|/ˌɪndɪˈvɪdʒuəl/
industry|工业；行业|The film industry is growing.|/ˈɪndəstri/
influence|影响|Parents influence their children.|/ˈɪnfluəns/
inform|通知|Please inform me of any changes.|/ɪnˈfɔːm/
initial|最初的|The initial plan was changed.|/ɪˈnɪʃl/
injure|伤害|He injured his back while lifting.|/ˈɪndʒə(r)/
inner|内部的|She has a strong inner strength.|/ˈɪnə(r)/
innocent|无辜的|The court found him innocent.|/ˈɪnəsnt/
innovation|创新|Innovation drives economic growth.|/ˌɪnəˈveɪʃn/
input|输入；投入|The system needs more input.|/ˈɪnpʊt/
insist|坚持|He insisted on paying the bill.|/ɪnˈsɪst/
inspect|检查；视察|Officials inspected the factory.|/ɪnˈspekt/
inspire|鼓舞；启发|Her story inspired many students.|/ɪnˈspaɪə(r)/
install|安装|I installed the software on my laptop.|/ɪnˈstɔːl/
instance|例子；实例|For instance, reading helps vocabulary.|/ˈɪnstəns/
instead|代替；反而|I stayed home instead of going out.|/ɪnˈsted/
institute|机构；学院|He works at a research institute.|/ˈɪnstɪtjuːt/
instruction|指示；说明|Follow the instructions carefully.|/ɪnˈstrʌkʃn/
instrument|仪器；乐器|She plays a musical instrument.|/ˈɪnstrəmənt/
insult|侮辱|Do not insult others.|/ɪnˈsʌlt/
insurance|保险|He bought car insurance.|/ɪnˈʃʊərəns/
intend|打算；意图|I intend to study abroad.|/ɪnˈtend/
intense|强烈的；紧张的|The competition was intense.|/ɪnˈtens/
intent|意图；专心的|He was intent on finishing the task.|/ɪnˈtent/
interact|互动；交流|Students interact in group work.|/ˌɪntərˈækt/
interest|兴趣；利益|She has an interest in history.|/ˈɪntrəst/
internal|内部的|The company has internal rules.|/ɪnˈtɜːnl/
interpret|解释；口译|How do you interpret his silence?|/ɪnˈtɜːprɪt/
interview|面试；采访|I have a job interview tomorrow.|/ˈɪntəvjuː/
introduce|介绍；引进|Let me introduce myself.|/ˌɪntrəˈdjuːs/
invent|发明|Who invented the telephone?|/ɪnˈvent/
invest|投资|They invested in a new business.|/ɪnˈvest/
invite|邀请|We invited them to the party.|/ɪnˈvaɪt/
involve|涉及；使参与|The job involves a lot of travel.|/ɪnˈvɒlv/
isolate|隔离|The patient was isolated for a week.|/ˈaɪsəleɪt/
issue|问题；发行|This is a serious issue.|/ˈɪʃuː/
item|物品；项目|Each item has a price tag.|/ˈaɪtəm/
jacket|夹克|He wore a warm jacket.|/ˈdʒækɪt/
job|工作；职位|She found a new job.|/dʒɒb/
join|加入；连接|Come and join our club.|/dʒɔɪn/
joint|共同的；关节|It was a joint effort.|/dʒɔɪnt/
joke|笑话|He told a funny joke.|/dʒəʊk/
journal|日记；期刊|She keeps a journal every day.|/ˈdʒɜːnl/
journey|旅程|The journey took three hours.|/ˈdʒɜːni/
joy|快乐|The children jumped with joy.|/dʒɔɪ/
judge|判断；法官|Do not judge a book by its cover.|/dʒʌdʒ/
juice|果汁|I drank a glass of orange juice.|/dʒuːs/
jump|跳|The cat jumped onto the table.|/dʒʌmp/
junior|年少的；初级的|He is a junior developer.|/ˈdʒuːniə(r)/
just|仅仅；刚刚；公正|I just finished my homework.|/dʒʌst/
keen|热衷的；敏锐的|She is keen on learning English.|/kiːn/
keep|保持；保存|Keep the room clean.|/kiːp/
key|钥匙；关键的；答案|This is the key to success.|/kiː/
kick|踢|He kicked the ball into the goal.|/kɪk/
kill|杀死|The cold killed the plants.|/kɪl/
kind|种类；善良的|What kind of book do you like?|/kaɪnd/
king|国王|The king lived in a castle.|/kɪŋ/
kiss|吻|She kissed her mother goodbye.|/kɪs/
kitchen|厨房|He cooked in the kitchen.|/ˈkɪtʃɪn/
knee|膝盖|He fell and hurt his knee.|/niː/
knife|刀|Cut the bread with a knife.|/naɪf/
knock|敲；撞|Someone is knocking at the door.|/nɒk/
know|知道；认识|I know the answer.|/nəʊ/
knowledge|知识|Knowledge is the most powerful tool we have.|/ˈnɒlɪdʒ/
lab|实验室|We worked in the chemistry lab.|/læb/
label|标签；标注|Read the label before taking the medicine.|/ˈleɪbl/
lack|缺乏|The plan lacks detail.|/læk/
lady|女士|The lady in red is my aunt.|/ˈleɪdi/
lake|湖|We went boating on the lake.|/leɪk/
land|陆地；着陆|The plane landed safely.|/lænd/
language|语言|English is a widely used language.|/ˈlæŋɡwɪdʒ/
large|大的|A large number of people came.|/lɑːdʒ/
last|最后的；持续；上一次|The meeting lasted two hours.|/lɑːst/
late|迟的；晚的|I was late for the meeting.|/leɪt/
later|后来；稍后|I will call you later.|/ˈleɪtə(r)/
laugh|笑|A good laugh makes you feel better.|/lɑːf/
launch|发射；发起|They launched a new product.|/lɔːntʃ/
law|法律；规律|Everyone must obey the law.|/lɔː/
lay|放置；铺设；产卵|He laid the book on the table.|/leɪ/
lazy|懒惰的|He is too lazy to clean his room.|/ˈleɪzi/
lead|领导；导致；铅|Hard work leads to success.|/liːd/
leader|领导者|She is a natural leader.|/ˈliːdə(r)/
leaf|叶子|The leaves turn yellow in autumn.|/liːf/
league|联盟； league|He plays in the football league.|/liːɡ/
learn|学习|I want to learn Spanish.|/lɜːn/
least|最少的|At least twenty people came.|/liːst/
leave|离开；留下|I leave home at seven.|/liːv/
lecture|讲座；讲课|The professor gave a lecture on history.|/ˈlektʃə(r)/
left|左边的；离开|Turn left at the corner.|/left/
leg|腿|He broke his leg in the match.|/leɡ/
legal|合法的；法律的|It is legal to do so.|/ˈliːɡl/
lend|借出|Can you lend me some money?|/lend/
length|长度|The length of the river is 500 km.|/leŋθ/
less|更少的|I have less time this week.|/les/
lesson|课；教训|I learned a valuable lesson.|/ˈlesn/
let|让|Let me help you.|/let/
letter|信；字母|She wrote a letter to her friend.|/ˈletə(r)/
level|水平；级别|His English level is high.|/ˈlevl/
liberal|开明的；自由的|She has liberal views on education.|/ˈlɪbərəl/
library|图书馆|I borrowed a book from the library.|/ˈlaɪbrəri/
license|执照；许可|He got a driving license.|/ˈlaɪsns/
lie|躺；说谎；谎言|Do not tell a lie.|/laɪ/
life|生活；生命|Life is short.|/laɪf/
lift|举起；电梯|He lifted the box easily.|/lɪft/
light|光；轻的；点燃|Turn on the light, please.|/laɪt/
likely|可能的|He is likely to succeed.|/ˈlaɪkli/
limit|限制|We have a time limit of one hour.|/ˈlɪmɪt/
line|线；排队；台词|There is a long line at the bank.|/laɪn/
link|连接；联系|There is a link between diet and health.|/lɪŋk/
lion|狮子|The lion is the king of animals.|/ˈlaɪən/
list|列表；列出|Make a list of what you need.|/lɪst/
listen|听|Listen to me carefully.|/ˈlɪsn/
little|小的；少量|There is little time left.|/ˈlɪtl/
live|居住；现场的|I live near the school.|/lɪv/
load|装载；负担|The truck carries a heavy load.|/ləʊd/
loan|贷款|He took out a bank loan.|/ləʊn/
local|当地的|We visited a local market.|/ˈləʊkl/
locate|找到；位于|The school is located downtown.|/ləʊˈkeɪt/
lock|锁|Lock the door before you leave.|/lɒk/
lonely|孤独的|He felt lonely in the new city.|/ˈləʊnli/
long|长的|The river is very long.|/lɒŋ/
look|看；看起来|You look tired today.|/lʊk/
loose|松的；宽松的|The screw is loose.|/luːs/
lose|失去；输|I do not want to lose this chance.|/luːz/
loss|损失；失去|The company suffered a big loss.|/lɒs/
lot|很多；一批|I learned a lot from the course.|/lɒt/
loud|大声的|The music is too loud.|/laʊd/
love|爱；喜爱|I love reading novels.|/lʌv/
low|低的|The price is quite low.|/ləʊ/
loyal|忠诚的|He is loyal to his friends.|/ˈlɔɪəl/
luck|运气|Good luck on your exam!|/lʌk/
lunch|午餐|We had lunch at noon.|/lʌntʃ/
luxury|奢侈；奢侈品|This watch is a luxury item.|/ˈlʌkʃəri/
machine|机器|The machine works automatically.|/məˈʃiːn/
magazine|杂志|I read a magazine on the train.|/ˌmæɡəˈziːn/
magic|魔法；神奇的|The show had a magic performance.|/ˈmædʒɪk/
mail|邮件；邮寄|I sent the letter by mail.|/meɪl/
main|主要的|What is the main idea of the text?|/meɪn/
maintain|维持；保养|We must maintain the equipment.|/meɪnˈteɪn/
major|主要的；专业；主修|What is your major?|/ˈmeɪdʒə(r)/
make|制作；使|She made a cake for the party.|/meɪk/
male|男性的|The male students stand on the left.|/meɪl/
manage|设法做到；管理|She managed to finish on time.|/ˈmænɪdʒ/
manner|方式；礼貌|He spoke in a polite manner.|/ˈmænə(r)/
many|许多|Many students came to the lecture.|/ˈmeni/
map|地图|We used a map to find the way.|/mæp/
march|行军；三月|The soldiers marched forward.|/mɑːtʃ/
mark|标记；分数|He got full marks in the test.|/mɑːk/
market|市场|The market is open every day.|/ˈmɑːkɪt/
marry|结婚|They got married last summer.|/ˈmæri/
mass|大量；质量；群众|There is a mass of information online.|/mæs/
master|掌握；大师|He mastered the skill quickly.|/ˈmɑːstə(r)/
match|比赛；匹配|The tie does not match your shirt.|/mætʃ/
material|材料；素材|The material is soft and light.|/məˈtɪəriəl/
matter|事情；要紧|It does not matter.|/ˈmætə(r)/
mature|成熟的|He is mature for his age.|/məˈtʃʊə(r)/
maximum|最大值的|The maximum speed is 120 km/h.|/ˈmæksɪməm/
maybe|也许|Maybe he forgot the meeting.|/ˈmeɪbi/
mayor|市长|The mayor opened the new bridge.|/meə(r)/
meal|一餐|We had a big meal together.|/miːl/
mean|意为；吝啬的；平均|What does this word mean?|/miːn/
meaning|意义；含义|What is the meaning of life?|/ˈmiːnɪŋ/
measure|测量；措施|We took measures to reduce waste.|/ˈmeʒə(r)/
meat|肉|He does not eat much meat.|/miːt/
media|媒体|The media reported the event.|/ˈmiːdiə/
medical|医学的|She works in a medical team.|/ˈmedɪkl/
medicine|药；医学|Take this medicine twice a day.|/ˈmedsn/
medium|中等的；媒介|The shirt is medium size.|/ˈmiːdiəm/
meet|遇见；满足|Nice to meet you.|/miːt/
meeting|会议|The meeting starts at nine.|/ˈmiːtɪŋ/
member|成员|He is a member of the club.|/ˈmembə(r)/
memory|记忆；内存|She has a good memory.|/ˈmeməri/
mention|提到|He mentioned your name today.|/ˈmenʃn/
menu|菜单|Can I see the menu, please?|/ˈmenjuː/
mercy|仁慈；宽恕|The king showed mercy to the prisoners.|/ˈmɜːsi/
mere|仅仅的|It is a mere formality.|/mɪə(r)/
merit|优点；价值|The plan has many merits.|/ˈmerɪt/
message|消息；信息|I got a message from him.|/ˈmesɪdʒ/
method|方法|We need a better method.|/ˈmeθəd/
middle|中间|She sits in the middle of the row.|/ˈmɪdl/
might|可能；力量|He might be at home.|/maɪt/
mild|温和的；轻微的|The winter here is mild.|/maɪld/
mile|英里|We walked for a mile.|/maɪl/
military|军事的|He serves in the military.|/ˈmɪlətri/
million|百万|The city has a million people.|/ˈmɪljən/
mind|头脑；介意|Do you mind if I open the window?|/maɪnd/
minimum|最小值|The minimum age is eighteen.|/ˈmɪnɪməm/
minister|部长；牧师|He became a government minister.|/ˈmɪnɪstə(r)/
minor|次要的；未成年人|It is a minor problem.|/ˈmaɪnə(r)/
minute|分钟；会议记录|Wait a minute, please.|/ˈmɪnɪt/
miracle|奇迹|It was a miracle that he survived.|/ˈmɪrəkl/
mirror|镜子|She looked in the mirror.|/ˈmɪrə(r)/
miss|错过；想念|I miss my family.|/mɪs/
mission|任务；使命|The team completed the mission.|/ˈmɪʃn/
mistake|错误|Everybody makes mistakes.|/mɪˈsteɪk/
mix|混合|Mix the flour with water.|/mɪks/
mobile|可移动的；手机|He bought a new mobile phone.|/ˈməʊbaɪl/
mode|模式|The device has two modes.|/məʊd/
model|模型；模范|She is a model student.|/ˈmɒdl/
modern|现代的|Modern technology changes our lives.|/ˈmɒdn/
modest|谦虚的|He is modest about his achievements.|/ˈmɒdɪst/
moment|时刻|Wait a moment, please.|/ˈməʊmənt/
moral|道德的；寓意|The story has a moral lesson.|/ˈmɒrəl/
more|更多的|I need more information.|/mɔː(r)/
morning|早晨|I read English every morning.|/ˈmɔːnɪŋ/
most|最多的；大多数|Most students passed the exam.|/məʊst/
mother|母亲|My mother is a nurse.|/ˈmʌðə(r)/
motion|运动；提议|The motion was passed at the meeting.|/ˈməʊʃn/
motivate|激励|The prize motivated the students.|/ˈməʊtɪveɪt/
motor|发动机|The motor stopped suddenly.|/ˈməʊtə(r)/
mountain|山|We climbed the high mountain.|/ˈmaʊntən/
mouse|老鼠；鼠标|The cat caught a mouse.|/maʊs/
mouth|嘴|Open your mouth and say "ah".|/maʊθ/
move|移动；感动|The story moved us to tears.|/muːv/
movie|电影|Let us watch a movie tonight.|/ˈmuːvi/
much|许多|Thank you very much.|/mʌtʃ/
multiple|多个的|The question has multiple answers.|/ˈmʌltɪpl/
murder|谋杀|The murder was solved quickly.|/ˈmɜːdə(r)/
muscle|肌肉|Exercise builds muscle.|/ˈmʌsl/
museum|博物馆|We visited an art museum.|/mjuˈziːəm/
music|音乐|She likes classical music.|/ˈmjuːzɪk/
must|必须|You must finish the work today.|/mʌst/
mutual|相互的|We have mutual respect.|/ˈmjuːtʃuəl/
mystery|谜；神秘|The old house is full of mystery.|/ˈmɪstri/

# ---- N-Z ----
internet|互联网；网络|The internet connects people around the world.|/ˈɪntənet/
protocol|协议；规程|The two systems follow the same protocol.|/ˈprəʊtəkɒl/
header|标题；页眉；头部|Write your name in the header of the page.|/ˈhedə(r)/
footer|页脚；底部|The page number is in the footer.|/ˈfʊtə(r)/
database|数据库|We stored the data in a database.|/ˈdeɪtəbeɪs/
software|软件|I installed new software on my computer.|/ˈsɒftweə(r)/
hardware|硬件|The hardware needs an upgrade.|/ˈhɑːdweə(r)/
algorithm|算法|The algorithm solves the problem efficiently.|/ˈælɡərɪðəm/
programming|编程|She studies programming at college.|/ˈprəʊɡræmɪŋ/
ttf|（字体格式）TrueType 字体|The website uses a ttf font file.|/tiːtiːef/
nail|钉子；指甲|He hammered a nail into the wall.|/neɪl/
naked|赤裸的|The child ran naked on the beach.|/ˈneɪkɪd/
name|名字|What is your name?|/neɪm/
narrow|狭窄的|The street is narrow and busy.|/ˈnærəʊ/
nation|国家；民族|The nation celebrated its holiday.|/ˈneɪʃn/
natural|自然的|It is natural to feel nervous.|/ˈnætʃrəl/
nature|自然；本质|We should protect nature.|/ˈneɪtʃə(r)/
near|近的；靠近|The school is near my home.|/nɪə(r)/
nearly|几乎|I nearly forgot the meeting.|/ˈnɪəli/
necessary|必要的|It is necessary to sleep well.|/ˈnesəsri/
need|需要|I need your help.|/niːd/
negative|消极的；否定的|Do not have a negative attitude.|/ˈneɡətɪv/
neglect|忽视|He neglected his health.|/nɪˈɡlekt/
neighbour|邻居|My neighbour is very kind.|/ˈneɪbə(r)/
neither|两者都不|Neither answer is correct.|/ˈnaɪðə(r)/
nervous|紧张的|I felt nervous before the interview.|/ˈnɜːvəs/
nest|巢|The bird built a nest in the tree.|/nest/
net|网；净的|The fisherman cast his net.|/net/
network|网络|The company has a global network.|/ˈnetwɜːk/
never|从不|I have never seen such a film.|/ˈnevə(r)/
new|新的|This is a new approach.|/njuː/
news|新闻|I watched the news on TV.|/njuːz/
newspaper|报纸|He reads the newspaper every morning.|/ˈnjuːzpeɪpə(r)/
next|下一个；接着|We will meet next week.|/nekst/
nice|好的；友好的|It is nice to meet you.|/naɪs/
noble|高尚的；贵族的|He has a noble character.|/ˈnəʊbl/
noise|噪音|The noise kept me awake.|/nɔɪz/
normal|正常的|It is normal to feel tired.|/ˈnɔːml/
north|北方|The wind blows from the north.|/nɔːθ/
note|笔记；注意；便条|Take notes during the lecture.|/nəʊt/
nothing|没有什么|Nothing is impossible.|/ˈnʌθɪŋ/
notice|注意；通知|Did you notice the change?|/ˈnəʊtɪs/
novel|小说|She is reading a new novel.|/ˈnɒvl/
now|现在|I am busy now.|/naʊ/
nowhere|无处|There was nowhere to sit.|/ˈnəʊweə(r)/
number|数字；号码|What is your phone number?|/ˈnʌmbə(r)/
nurse|护士|The nurse cared for the patient.|/nɜːs/
nut|坚果|Nuts are good for health.|/nʌt/
obey|服从；遵守|We must obey the rules.|/əˈbeɪ/
object|物体；反对|What is that strange object?|/ˈɒbdʒɪkt/
objective|目标；客观的|Our objective is clear.|/əbˈdʒektɪv/
obligation|义务|It is our obligation to help.|/ˌɒblɪˈɡeɪʃn/
observe|观察；遵守|We observed the stars at night.|/əbˈzɜːv/
obtain|获得|He obtained a visa last week.|/əbˈteɪn/
obvious|明显的|The answer is obvious to all.|/ˈɒbviəs/
occasion|场合；时机|This is a special occasion.|/əˈkeɪʒn/
occupy|占据；占用|The desk occupies too much space.|/ˈɒkjupaɪ/
occur|发生；出现|The accident occurred at night.|/əˈkɜː(r)/
ocean|海洋|The ocean is deep and wide.|/ˈəʊʃn/
odd|奇怪的；奇数的|There is something odd about him.|/ɒd/
offend|冒犯|I did not mean to offend you.|/əˈfend/
offer|提供；主动提出|He offered to help me.|/ˈɒfə(r)/
office|办公室|I work in a busy office.|/ˈɒfɪs/
officer|官员；军官|The officer checked my ID.|/ˈɒfɪsə(r)/
official|官方的；官员|This is an official statement.|/əˈfɪʃl/
often|经常|He often goes to the gym.|/ˈɒfn/
oil|油；石油|The car is low on oil.|/ɔɪl/
old|老的；旧的|This is an old tradition.|/əʊld/
omit|省略；遗漏|Do not omit any details.|/əˈmɪt/
once|一次；曾经|I have been there once.|/wʌns/
one|一；一个|One day you will understand.|/wʌn/
only|仅仅；唯一的|He is the only child.|/ˈəʊnli/
open|打开；开放的|Please open the window.|/ˈəʊpən/
operate|操作；运转；手术|The doctor operated on the patient.|/ˈɒpəreɪt/
operation|操作；手术|The operation was successful.|/ˌɒpəˈreɪʃn/
opinion|观点；意见|In my opinion, the plan is good.|/əˈpɪnjən/
opponent|对手|He defeated his opponent easily.|/əˈpəʊnənt/
opportunity|机会|This project gives me a great opportunity to improve myself.|/ˌɒpəˈtjuːnəti/
oppose|反对|Many people opposed the plan.|/əˈpəʊz/
option|选择；选项|We have several options.|/ˈɒpʃn/
orange|橙子；橙色|She ate an orange after lunch.|/ˈɒrɪndʒ/
order|命令；顺序；订购|The books are in alphabetical order.|/ˈɔːdə(r)/
ordinary|普通的|He is an ordinary worker.|/ˈɔːdnri/
organ|器官；机构|The heart is an important organ.|/ˈɔːɡən/
organization|组织|She works for a charity organization.|/ˌɔːɡənaɪˈzeɪʃn/
origin|起源；出身|The word has a Latin origin.|/ˈɒrɪdʒɪn/
original|原始的；原创的|This is an original idea.|/əˈrɪdʒənl/
other|其他的|Do you have any other questions?|/ˈʌðə(r)/
otherwise|否则；另外|Hurry up, otherwise you will be late.|/ˈʌðəwaɪz/
ought|应该|You ought to apologize.|/ɔːt/
out|出去；熄灭|He went out for a walk.|/aʊt/
outcome|结果|The outcome was unexpected.|/ˈaʊtkʌm/
outdoor|户外的|We enjoyed outdoor activities.|/ˌaʊtˈdɔː(r)/
outer|外部的|The outer wall needs painting.|/ˈaʊtə(r)/
output|输出；产量|The output increased this year.|/ˈaʊtpʊt/
outside|在外面|It is cold outside.|/ˌaʊtˈsaɪd/
over|在……上方；结束|The bridge is over the river.|/ˈəʊvə(r)/
overcome|克服|She overcame many difficulties.|/ˌəʊvəˈkʌm/
overflow|溢出|The river overflowed after the rain.|/ˌəʊvəˈfləʊ/
overview|概述|The book gives an overview of the topic.|/ˈəʊvəvjuː/
owe|欠；归功于|I owe you a favour.|/əʊ/
own|自己的；拥有|He has his own car.|/əʊn/
owner|所有者|Who is the owner of this dog?|/ˈəʊnə(r)/
pace|步伐；速度|He walked at a slow pace.|/peɪs/
pack|打包；一包|She packed her suitcase last night.|/pæk/
page|页|Turn to page ten.|/peɪdʒ/
pain|疼痛|I have a pain in my back.|/peɪn/
paint|绘画；油漆|She painted the wall blue.|/peɪnt/
pair|一对；一双|I bought a pair of shoes.|/peə(r)/
panel|面板；小组|A panel of experts reviewed the plan.|/ˈpænl/
paper|纸；论文；试卷|He published a paper on the subject.|/ˈpeɪpə(r)/
parent|父母|My parents are teachers.|/ˈpeərənt/
park|公园；停车|We walked in the park.|/pɑːk/
part|部分；角色|This is an important part of the plan.|/pɑːt/
participate|参与|Everyone participated in the discussion.|/pɑːˈtɪsɪpeɪt/
particular|特别的；特定的|Are you looking for a particular book?|/pəˈtɪkjələ(r)/
partner|伙伴|He is my business partner.|/ˈpɑːtnə(r)/
party|聚会；党派|We had a party last Saturday.|/ˈpɑːti/
pass|通过；传递|I hope I can pass the exam.|/pɑːs/
passage|段落；通道|Read the passage carefully.|/ˈpæsɪdʒ/
passion|热情|She has a passion for music.|/ˈpæʃn/
past|过去；经过|In the past, things were different.|/pɑːst/
path|小路；路径|We followed the path to the village.|/pɑːθ/
patient|病人；耐心的|The doctor examined the patient.|/ˈpeɪʃnt/
pattern|模式；图案|The pattern repeats every four weeks.|/ˈpætn/
pause|暂停|He paused for a moment to think.|/pɔːz/
pay|支付|I paid for the tickets online.|/peɪ/
peace|和平|The two countries live in peace.|/piːs/
peak|山峰；顶峰|The mountain peak is covered with snow.|/piːk/
pear|梨|She ate a juicy pear.|/peə(r)/
peer|同龄人；凝视|He is popular among his peers.|/pɪə(r)/
pen|钢笔|I write with a blue pen.|/pen/
pencil|铅笔|He drew with a pencil.|/ˈpensl/
people|人们|Many people came to the show.|/ˈpiːpl/
per|每|The room costs 100 yuan per night.|/pɜː(r)/
percent|百分之|Prices rose by ten percent.|/pəˈsent/
perfect|完美的|Practice makes perfect.|/ˈpɜːfɪkt/
perform|表演；执行|The band performed on stage.|/pəˈfɔːm/
performance|表现；演出|Her performance was excellent.|/pəˈfɔːməns/
perhaps|也许|Perhaps he is right.|/pəˈhæps/
period|时期；句号|This is a difficult period for him.|/ˈpɪəriəd/
permanent|永久的|He found a permanent job.|/ˈpɜːmənənt/
permit|允许|Smoking is not permitted here.|/pəˈmɪt/
person|人|He is a nice person.|/ˈpɜːsn/
personal|个人的；私人的|This is my personal opinion.|/ˈpɜːsənl/
perspective|观点；视角|Look at it from a new perspective.|/pəˈspektɪv/
persuade|说服|I persuaded him to see a doctor.|/pəˈsweɪd/
pet|宠物|They have a pet cat.|/pet/
phase|阶段|The project is in its final phase.|/feɪz/
phone|电话；手机|I called him on the phone.|/fəʊn/
photo|照片|She showed me a photo of her family.|/ˈfəʊtəʊ/
phrase|短语|Learn this useful phrase.|/freɪz/
physical|身体的；物理的|Physical exercise is important.|/ˈfɪzɪkl/
piano|钢琴|She plays the piano well.|/piˈænəʊ/
pick|挑选；捡|Pick a card from the deck.|/pɪk/
picture|图画；照片|Draw a picture of your house.|/ˈpɪktʃə(r)/
piece|片；块；件|He tore a piece of paper.|/piːs/
pile|堆|There is a pile of books on the desk.|/paɪl/
pill|药片|Take one pill after meals.|/pɪl/
pilot|飞行员|He wants to be a pilot.|/ˈpaɪlət/
pin|别针；钉住|She pinned the note to the board.|/pɪn/
pink|粉色的|She wore a pink dress.|/pɪŋk/
pipe|管子|Water flows through the pipe.|/paɪp/
pity|遗憾；同情|What a pity that you cannot come!|/ˈpɪti/
place|地方；放置|This is a quiet place.|/pleɪs/
plan|计划|What is your plan for the weekend?|/plæn/
plane|飞机|The plane took off on time.|/pleɪn/
plant|植物；种植|Plants need sunlight and water.|/plɑːnt/
plastic|塑料的|This bag is made of plastic.|/ˈplæstɪk/
plate|盘子|Put the food on the plate.|/pleɪt/
play|玩；播放；戏剧|The children play in the garden.|/pleɪ/
pleasant|愉快的；舒适的|The weather is pleasant today.|/ˈpleznt/
please|请；使高兴|Please sit down.|/pliːz/
pleasure|快乐；乐事|It is my pleasure to help you.|/ˈpleʒə(r)/
plenty|大量|There is plenty of time.|/ˈplenti/
plot|情节；阴谋|The novel has an interesting plot.|/plɒt/
plural|复数|What is the plural form of this noun?|/ˈplʊərəl/
pocket|口袋|He put the keys in his pocket.|/ˈpɒkɪt/
poem|诗|She wrote a poem about spring.|/ˈpəʊɪm/
poet|诗人|He is a famous poet.|/ˈpəʊɪt/
point|点；指出；重点|What is the main point of the article?|/pɔɪnt/
police|警察|The police arrived quickly.|/pəˈliːs/
policy|政策|The company changed its policy.|/ˈpɒləsi/
polite|礼貌的|Please be polite to others.|/pəˈlaɪt/
political|政治的|He is interested in political issues.|/pəˈlɪtɪkl/
pool|池塘；水池|Children played in the pool.|/puːl/
poor|贫穷的；差的|The room is in poor condition.|/pɔː(r)/
popular|受欢迎的|This song is popular among young people.|/ˈpɒpjələ(r)/
population|人口|The city has a large population.|/ˌpɒpjuˈleɪʃn/
position|位置；职位|He applied for a new position.|/pəˈzɪʃn/
positive|积极的；肯定的|Keep a positive attitude.|/ˈpɒzətɪv/
possess|拥有|He possesses great talent.|/pəˈzes/
possibility|可能性|There is a possibility of rain.|/ˌpɒsəˈbɪləti/
possible|可能的|It is possible to finish today.|/ˈpɒsəbl/
post|邮寄；帖子；岗位|I sent the letter by post.|/pəʊst/
pot|锅；罐|She cooked soup in a pot.|/pɒt/
potential|潜在的；潜力|The plan has great potential.|/pəˈtenʃl/
pound|英镑；磅；敲打|The book costs five pounds.|/paʊnd/
pour|倒；涌出|He poured a cup of tea.|/pɔː(r)/
power|力量；电力|The power went off last night.|/ˈpaʊə(r)/
practical|实用的；实践的|This is a practical solution.|/ˈpræktɪkl/
practice|练习|Practice makes perfect.|/ˈpræktɪs/
praise|赞扬|The teacher praised her work.|/preɪz/
pray|祈祷|They prayed for good weather.|/preɪ/
precise|精确的|Give me the precise figure.|/prɪˈsaɪs/
predict|预测|No one can predict the future.|/prɪˈdɪkt/
prefer|更喜欢|I prefer tea to coffee.|/prɪˈfɜː(r)/
prepare|准备|She prepared for the exam carefully.|/prɪˈpeə(r)/
present|现在的；出席的；呈现|He was present at the meeting.|/ˈpreznt/
preserve|保护；保存|We must preserve the old building.|/prɪˈzɜːv/
president|总统；主席|The president gave a speech.|/ˈprezɪdənt/
press|按；压；新闻界|Press this button to start.|/pres/
pressure|压力|He is under a lot of pressure.|/ˈpreʃə(r)/
pretend|假装|He pretended to be asleep.|/prɪˈtend/
pretty|漂亮的；相当|She looks pretty today.|/ˈprɪti/
prevent|阻止|The rain prevented us from going out.|/prɪˈvent/
price|价格|The price is reasonable.|/praɪs/
pride|骄傲；自豪|She takes pride in her work.|/praɪd/
primary|主要的；初级的|This is a primary concern.|/ˈpraɪməri/
principle|原则|He acts on firm principles.|/ˈprɪnsəpl/
print|打印|Please print the document.|/prɪnt/
prior|先前的|Please give prior notice.|/ˈpraɪə(r)/
priority|优先事项|Safety is our top priority.|/praɪˈɒrəti/
prison|监狱|He spent a year in prison.|/ˈprɪzn/
private|私人的|This is a private conversation.|/ˈpraɪvət/
prize|奖品|She won first prize in the contest.|/praɪz/
probably|大概；很可能|He is probably at home.|/ˈprɒbəbli/
problem|问题|We can solve this problem together.|/ˈprɒbləm/
process|过程；处理|The process takes about an hour.|/ˈprəʊses/
produce|生产；产生|The farm produces a lot of milk.|/prəˈdjuːs/
product|产品|This product is very popular.|/ˈprɒdʌkt/
profession|职业|Teaching is a demanding profession.|/prəˈfeʃn/
professional|专业的|She is a professional singer.|/prəˈfeʃənl/
proficiency|熟练；精通|His proficiency in English is impressive.|/prəˈfɪʃnsi/
profile|个人资料；轮廓|Please update your profile.|/ˈprəʊfaɪl/
profit|利润|The company made a big profit.|/ˈprɒfɪt/
program|程序；项目；节目|She wrote a computer program.|/ˈprəʊɡræm/
progress|进步；进展|You have made great progress.|/ˈprəʊɡres/
project|项目；工程|Our project is almost finished.|/ˈprɒdʒekt/
promise|承诺|He promised to come on time.|/ˈprɒmɪs/
promote|促进；晋升|She was promoted to manager.|/prəˈməʊt/
prompt|迅速的；提示|Thank you for your prompt reply.|/prɒmpt/
pronounce|发音|How do you pronounce this word?|/prəˈnaʊns/
proof|证据；证明|There is no proof of this claim.|/pruːf/
proper|适当的；正确的|Please use the proper method.|/ˈprɒpə(r)/
property|财产；性质|This is private property.|/ˈprɒpəti/
proposal|提议；方案|She submitted a new proposal.|/prəˈpəʊzl/
propose|提议|I propose we take a break.|/prəˈpəʊz/
protect|保护|Sunglasses protect your eyes.|/prəˈtekt/
protein|蛋白质|Eggs are a good source of protein.|/ˈprəʊtiːn/
protest|抗议|The workers protested against the cuts.|/ˈprəʊtest/
proud|骄傲的|I am proud of my achievements.|/praʊd/
prove|证明|He proved his point with facts.|/pruːv/
provide|提供|The school provides free books.|/prəˈvaɪd/
public|公共的；公众|This is a public place.|/ˈpʌblɪk/
publish|出版；发表|The article was published online.|/ˈpʌblɪʃ/
pull|拉|He pulled the door open.|/pʊl/
punctual|准时的|Please be punctual for the meeting.|/ˈpʌŋktʃuəl/
punish|惩罚|The boy was punished for lying.|/ˈpʌnɪʃ/
pupil|学生；瞳孔|The pupil answered the question.|/ˈpjuːpl/
purchase|购买|She made a purchase online.|/ˈpɜːtʃəs/
pure|纯净的；纯粹的|The water is pure and clean.|/pjʊə(r)/
purpose|目的|What is the purpose of this meeting?|/ˈpɜːpəs/
pursue|追求；从事|She decided to pursue a career in art.|/pəˈsjuː/
push|推|He pushed the door gently.|/pʊʃ/
put|放|Put the books on the shelf.|/pʊt/
puzzle|谜；使困惑|This puzzle is hard to solve.|/ˈpʌzl/
qualify|使合格；取得资格|He qualified as a doctor.|/ˈkwɒlɪfaɪ/
quality|质量；品质|The quality of the product is high.|/ˈkwɒləti/
quantity|数量|A large quantity of water is needed.|/ˈkwɒntəti/
quarrel|争吵|They quarrelled over money.|/ˈkwɒrəl/
question|问题；询问|May I ask a question?|/ˈkwestʃən/
quick|快的|He gave a quick answer.|/kwɪk/
quiet|安静的|Please keep quiet in the library.|/ˈkwaɪət/
quit|放弃；辞职|He quit smoking last year.|/kwɪt/
quite|相当；完全|The film is quite good.|/kwaɪt/
quote|引用；报价|He quoted a famous writer.|/kwəʊt/
race|比赛；种族|She won the race easily.|/reɪs/
radio|收音机；广播|I listen to the radio every morning.|/ˈreɪdiəʊ/
raise|提高；筹集；举起|They raised money for charity.|/reɪz/
range|范围|The price range is wide.|/reɪndʒ/
rapid|快速的|The city has rapid growth.|/ˈræpɪd/
rare|稀有的|This plant is rare in the wild.|/reə(r)/
rate|比率；速度；评价|The interest rate is low.|/reɪt/
rather|相当；宁愿|I would rather stay home.|/ˈrɑːðə(r)/
reach|到达；伸手够|We reached the top at noon.|/riːtʃ/
react|反应|How did he react to the news?|/riˈækt/
read|读|I read books every evening.|/riːd/
ready|准备好的|Are you ready for the test?|/ˈredi/
real|真实的|This is a real problem.|/rɪəl/
reality|现实|He faced reality at last.|/riˈæləti/
realize|意识到；实现|I realized my mistake too late.|/ˈriːəlaɪz/
really|真正地|I really enjoyed the film.|/ˈrɪəli/
reason|原因；推理|What is the reason for the delay?|/ˈriːzn/
reasonable|合理的|The price is quite reasonable.|/ˈriːznəbl/
recall|回忆；召回|I cannot recall his name.|/rɪˈkɔːl/
receive|收到|I received your letter yesterday.|/rɪˈsiːv/
recent|最近的|In recent years, things changed.|/ˈriːsnt/
recognize|认出；承认|I recognized her voice at once.|/ˈrekəɡnaɪz/
recommend|推荐|Can you recommend a good book?|/ˌrekəˈmend/
record|记录；唱片|She keeps a record of her expenses.|/ˈrekɔːd/
recover|恢复；痊愈|He recovered from the illness.|/rɪˈkʌvə(r)/
reduce|减少|We must reduce waste.|/rɪˈdjuːs/
refer|提及；参考|Refer to the dictionary if needed.|/rɪˈfɜː(r)/
reflect|反映；反射；思考|The results reflect the effort.|/rɪˈflekt/
reform|改革|The school reformed its exams.|/rɪˈfɔːm/
refuse|拒绝|He refused to answer.|/rɪˈfjuːz/
regard|认为；看待|I regard him as a friend.|/rɪˈɡɑːd/
region|地区|This region is known for wine.|/ˈriːdʒən/
register|登记；注册|She registered for the course.|/ˈredʒɪstə(r)/
regular|定期的；有规律的|He is a regular customer.|/ˈreɡjələ(r)/
regulate|调节；管理|The system regulates temperature.|/ˈreɡjuleɪt/
reinforce|加强|Practice reinforces learning.|/ˌriːɪnˈfɔːs/
reject|拒绝；驳回|The committee rejected the plan.|/rɪˈdʒekt/
relate|联系；叙述|This question relates to the topic.|/rɪˈleɪt/
relation|关系|The two countries have good relations.|/rɪˈleɪʃn/
relative|亲戚；相对的|We visited our relatives.|/ˈrelətɪv/
relax|放松|Relax and enjoy the music.|/rɪˈlæks/
release|释放；发布|The film was released last week.|/rɪˈliːs/
relevant|相关的|Please give relevant information.|/ˈreləvənt/
reliable|可靠的|He is a reliable friend.|/rɪˈlaɪəbl/
relief|宽慰；减轻|It was a relief to hear the news.|/rɪˈliːf/
religion|宗教|Freedom of religion is protected.|/rɪˈlɪdʒən/
rely|依靠|We rely on public transport.|/rɪˈlaɪ/
remain|保持；剩余|The door remained closed.|/rɪˈmeɪn/
remember|记得|I remember the day clearly.|/rɪˈmembə(r)/
remind|提醒|Please remind me of the meeting.|/rɪˈmaɪnd/
remote|遥远的；远程的|He works from a remote village.|/rɪˈməʊt/
remove|移除|Please remove your shoes.|/rɪˈmuːv/
repair|修理|The mechanic repaired the car.|/rɪˈpeə(r)/
repeat|重复|Could you repeat that, please?|/rɪˈpiːt/
replace|取代；更换|Nothing can replace hard work.|/rɪˈpleɪs/
reply|回答；回复|I am looking forward to your reply.|/rɪˈplaɪ/
report|报告；报道|She wrote a report on the project.|/rɪˈpɔːt/
represent|代表|He represents our school.|/ˌreprɪˈzent/
request|请求|I made a request for help.|/rɪˈkwest/
require|需要；要求|This job requires patience.|/rɪˈkwaɪə(r)/
rescue|营救|The firefighter rescued the child.|/ˈreskjuː/
research|研究|She does research on language learning.|/rɪˈsɜːtʃ/
reserve|预订；保留|I reserved a table for two.|/rɪˈzɜːv/
resident|居民|The residents of this town are friendly.|/ˈrezɪdənt/
resist|抵抗|He could not resist the temptation.|/rɪˈzɪst/
resolve|解决；决心|We resolved the conflict peacefully.|/rɪˈzɒlv/
resource|资源|The country has rich natural resources.|/rɪˈsɔːs/
respect|尊重|We should respect the elderly.|/rɪˈspekt/
respond|回应|He did not respond to my email.|/rɪˈspɒnd/
response|回应；反应|Her response was immediate.|/rɪˈspɒns/
responsible|负责的|He is responsible for the project.|/rɪˈspɒnsəbl/
rest|休息；剩余|Take a rest when you are tired.|/rest/
restore|恢复；修复|They restored the old painting.|/rɪˈstɔː(r)/
restrict|限制|The rule restricts car usage.|/rɪˈstrɪkt/
result|结果|The result was better than expected.|/rɪˈzʌlt/
retain|保留|She retained her position.|/rɪˈteɪn/
retire|退休|He retired at the age of sixty.|/rɪˈtaɪə(r)/
return|返回；归还|Please return the book on time.|/rɪˈtɜːn/
reveal|揭示|The study revealed a surprising fact.|/rɪˈviːl/
review|复习；回顾；评论|Review your notes before the exam.|/rɪˈvjuː/
revise|修订；复习|I revised my essay twice.|/rɪˈvaɪz/
reward|奖励|He got a reward for his honesty.|/rɪˈwɔːd/
rhythm|节奏|She danced to the rhythm of the music.|/ˈrɪðəm/
rice|米饭；大米|We had rice for lunch.|/raɪs/
rich|富有的；丰富的|The area is rich in natural resources.|/rɪtʃ/
ride|骑；乘|She rides a bike to school.|/raɪd/
right|正确的；权利；右边|You are right about this.|/raɪt/
rise|上升；升起|The sun rises in the east.|/raɪz/
risk|风险|There is a risk of failure.|/rɪsk/
rival|对手；竞争|The two teams are close rivals.|/ˈraɪvl/
river|河流|The river runs through the city.|/ˈrɪvə(r)/
road|路|The road is under repair.|/rəʊd/
robot|机器人|The factory uses robots.|/ˈrəʊbɒt/
rock|岩石；摇滚|The boat hit a rock.|/rɒk/
role|角色；作用|She plays an important role in the team.|/rəʊl/
roll|滚动；卷|The ball rolled down the hill.|/rəʊl/
roof|屋顶|The roof was damaged by the storm.|/ruːf/
room|房间；空间|There is no room for more furniture.|/ruːm/
root|根；根源|The roots of the plant are deep.|/ruːt/
rose|玫瑰；上升|She received a red rose.|/rəʊz/
rough|粗糙的；大致的|The surface is rough.|/rʌf/
round|圆的；围绕|The table is round.|/raʊnd/
route|路线|This is the shortest route.|/ruːt/
routine|常规|Exercise became part of his routine.|/ruːˈtiːn/
row|排；划船|We sat in the front row.|/rəʊ/
royal|皇家的|The royal family lives in the palace.|/ˈrɔɪəl/
rub|摩擦|He rubbed his tired eyes.|/rʌb/
rule|规则；统治|Everyone must follow the rules.|/ruːl/
run|跑；经营|He runs a small shop.|/rʌn/
rural|农村的|Rural life is quiet and peaceful.|/ˈrʊrəl/
rush|匆忙|Do not rush through your work.|/rʌʃ/
sacrifice|牺牲|He sacrificed his free time to help.|/ˈsækrɪfaɪs/
safe|安全的|The children are safe now.|/seɪf/
safety|安全|Safety comes first.|/ˈseɪfti/
sail|航行；帆|The boat sailed across the lake.|/seɪl/
salary|薪水|He got a raise in salary.|/ˈsæləri/
sale|销售；降价|The book is on sale now.|/seɪl/
sample|样本；样品|We tested a sample of the water.|/ˈsɑːmpl/
sand|沙子|Children played in the sand.|/sænd/
satisfy|满足|The result satisfied everyone.|/ˈsætɪsfaɪ/
sauce|酱汁|The dish needs more sauce.|/sɔːs/
save|拯救；节省；保存|Saving water is important.|/seɪv/
say|说|What did he say?|/seɪ/
scale|规模；刻度|The project is large in scale.|/skeɪl/
scarce|稀缺的|Water is scarce in the desert.|/skeəs/
scare|使害怕|The thunder scared the child.|/skeə(r)/
scene|场景；现场|The scene was beautiful.|/siːn/
schedule|日程；安排|The train is behind schedule.|/ˈʃedjuːl/
scheme|计划；方案|They proposed a new scheme.|/skiːm/
scholar|学者|He is a respected scholar.|/ˈskɒlə(r)/
school|学校|She goes to school by bus.|/skuːl/
science|科学|Science helps us understand the world.|/ˈsaɪəns/
scientific|科学的|We use scientific methods.|/ˌsaɪənˈtɪfɪk/
scientist|科学家|The scientist made a discovery.|/ˈsaɪəntɪst/
score|分数；得分|He got a high score in the test.|/skɔː(r)/
scratch|抓；刮|The cat scratched the sofa.|/skrætʃ/
screen|屏幕；筛|Do not stare at the screen too long.|/skriːn/
search|搜索|I searched for the word online.|/sɜːtʃ/
season|季节|Spring is my favourite season.|/ˈsiːzn/
seat|座位|Please take your seat.|/siːt/
secret|秘密|Can you keep a secret?|/ˈsiːkrət/
section|部分；章节|Read the first section.|/ˈsekʃn/
secure|安全的；获得|The data is secure.|/sɪˈkjʊə(r)/
security|安全|We need better security.|/sɪˈkjʊərəti/
see|看见|I can see the lake from here.|/siː/
seek|寻找；追求|He sought advice from a friend.|/siːk/
seem|似乎|He seems tired today.|/siːm/
seldom|很少|He seldom watches TV.|/ˈseldəm/
select|选择|Please select one option.|/sɪˈlekt/
sell|卖|They sell books and magazines.|/sel/
send|发送；寄|I sent you an email.|/send/
senior|年长的；高级的|She is a senior manager.|/ˈsiːniə(r)/
sense|感觉；意义|He has a sense of humour.|/sens/
sensitive|敏感的|She is sensitive to criticism.|/ˈsensətɪv/
sentence|句子；判决|Make a sentence with this word.|/ˈsentəns/
separate|分开的；分离|Keep the two files separate.|/ˈseprət/
series|系列|This is the first of a series.|/ˈsɪəriːz/
serious|严肃的；严重的|This is a serious matter.|/ˈsɪəriəs/
serve|服务；提供|The restaurant serves good food.|/sɜːv/
service|服务|The hotel is known for its service.|/ˈsɜːvɪs/
set|设置；一套|Please set the alarm for six.|/set/
settle|解决；安顿|They settled in a small town.|/ˈsetl/
several|几个|Several people called today.|/ˈsevrəl/
severe|严重的|The city faced a severe storm.|/sɪˈvɪə(r)/
shade|阴影；色度|Sit in the shade of the tree.|/ʃeɪd/
shadow|影子|His shadow was long in the sun.|/ˈʃædəʊ/
shake|摇动|Shake the bottle before use.|/ʃeɪk/
shall|将；会|We shall arrive at noon.|/ʃæl/
shape|形状|The box is square in shape.|/ʃeɪp/
share|分享；份额|Share your ideas with the group.|/ʃeə(r)/
sharp|锋利的；敏锐的|The knife is very sharp.|/ʃɑːp/
shave|剃|He shaves every morning.|/ʃeɪv/
she|她|She is my sister.|/ʃiː/
sheet|床单；一张|Please hand in a sheet of paper.|/ʃiːt/
shelf|架子|The books are on the top shelf.|/ʃelf/
shell|贝壳；壳|We found shells on the beach.|/ʃel/
shelter|庇护所|The shelter protects people from rain.|/ˈʃeltə(r)/
shift|转变；班次|The team worked the night shift.|/ʃɪft/
shine|照耀|The sun shone all day.|/ʃaɪn/
ship|船；运输|The goods were shipped abroad.|/ʃɪp/
shirt|衬衫|He wore a white shirt.|/ʃɜːt/
shock|震惊|The news shocked everyone.|/ʃɒk/
shoe|鞋|I bought a new pair of shoes.|/ʃuː/
shoot|射击；拍摄|They shot a film in the desert.|/ʃuːt/
shop|商店；购物|I went shopping yesterday.|/ʃɒp/
short|短的|It is a short distance.|/ʃɔːt/
should|应该|You should see a doctor.|/ʃʊd/
shoulder|肩膀|He carried the bag on his shoulder.|/ˈʃəʊldə(r)/
shout|喊叫|Do not shout in public.|/ʃaʊt/
show|展示；演出|Show me your photo.|/ʃəʊ/
shower|淋浴|I take a shower every morning.|/ˈʃaʊə(r)/
shrink|收缩|The sweater shrank in hot water.|/ʃrɪŋk/
shut|关闭|Please shut the window.|/ʃʌt/
shy|害羞的|The child is shy with strangers.|/ʃaɪ/
sick|生病的|He is sick and cannot come.|/sɪk/
side|边；侧面|There are trees on both sides.|/saɪd/
sign|标志；签名|Sign your name here.|/saɪn/
signal|信号|The signal is weak here.|/ˈsɪɡnəl/
significant|重要的；显著的|There is a significant difference.|/sɪɡˈnɪfɪkənt/
silence|沉默|There was silence in the room.|/ˈsaɪləns/
silent|沉默的|He remained silent during the meeting.|/ˈsaɪlənt/
silver|银色的|She wore a silver necklace.|/ˈsɪlvə(r)/
similar|相似的|The two cases are similar.|/ˈsɪmələ(r)/
simple|简单的|The answer is quite simple.|/ˈsɪmpl/
simply|仅仅；简单地|It is simply a matter of time.|/ˈsɪmpli/
since|自从；因为|I have known him since childhood.|/sɪns/
sincere|真诚的|He gave a sincere apology.|/sɪnˈsɪə(r)/
sing|唱|She sings beautifully.|/sɪŋ/
single|单一的；单身的|I only have a single question.|/ˈsɪŋɡl/
sink|下沉；水槽|The ship sank in the storm.|/sɪŋk/
sir|先生|Can I help you, sir?|/sɜː(r)/
sister|姐妹|My sister is a doctor.|/ˈsɪstə(r)/
sit|坐|Please sit down.|/sɪt/
site|地点；网站|This is a historic site.|/saɪt/
situation|情况|The situation is under control.|/ˌsɪtʃuˈeɪʃn/
six|六|There are six apples.|/sɪks/
size|尺寸|What size do you need?|/saɪz/
skill|技能|He has excellent writing skills.|/skɪl/
skin|皮肤|Sunscreen protects the skin.|/skɪn/
skirt|裙子|She wore a long skirt.|/skɜːt/
sky|天空|The sky is blue and clear.|/skaɪ/
sleep|睡觉|I sleep eight hours a day.|/sliːp/
slice|薄片|Cut a slice of bread.|/slaɪs/
slide|滑动；幻灯片|The drawer slides open easily.|/slaɪd/
slight|轻微的|There is a slight change.|/slaɪt/
slow|慢的|The train is slow but comfortable.|/sləʊ/
small|小的|It is a small village.|/smɔːl/
smart|聪明的|She is a smart student.|/smɑːt/
smell|闻；气味|The flowers smell sweet.|/smel/
smile|微笑|She smiled at the child.|/smaɪl/
smoke|烟；吸烟|Smoking is bad for your health.|/sməʊk/
smooth|光滑的；顺利的|The paper is smooth.|/smuːð/
snack|零食|I had a snack in the afternoon.|/snæk/
snow|雪|It snows in winter here.|/snəʊ/
so|如此；所以|The box is so heavy.|/səʊ/
social|社会的；社交的|Social media changes communication.|/ˈsəʊʃl/
society|社会|Society has changed a lot.|/səˈsaɪəti/
soft|柔软的|The pillow is soft.|/sɒft/
software|软件|I installed new software.|/ˈsɒftweə(r)/
soil|土壤|Plants need good soil.|/sɔɪl/
soldier|士兵|The soldier guarded the gate.|/ˈsəʊldʒə(r)/
solid|固体的；坚固的|The table is made of solid wood.|/ˈsɒlɪd/
solution|解决办法|We found a good solution.|/səˈluːʃn/
solve|解决|Can you solve this problem?|/sɒlv/
some|一些|I need some help.|/sʌm/
somebody|某人|Somebody is waiting for you.|/ˈsʌmbədi/
somehow|以某种方式|Somehow we finished on time.|/ˈsʌmhaʊ/
someone|某人|Someone left a message.|/ˈsʌmwʌn/
something|某事|There is something wrong.|/ˈsʌmθɪŋ/
sometimes|有时|Sometimes I walk to work.|/ˈsʌmtaɪmz/
somewhat|有点|I am somewhat tired.|/ˈsʌmwɒt/
somewhere|某地|He lives somewhere near here.|/ˈsʌmweə(r)/
son|儿子|Their son is a doctor.|/sʌn/
song|歌曲|She sang a beautiful song.|/sɒŋ/
soon|很快|I will be back soon.|/suːn/
sophomore|大二学生|He is a sophomore this year.|/ˈsɒfəmɔː(r)/
sorry|抱歉的|I am sorry for the delay.|/ˈsɒri/
sort|种类；分类|What sort of music do you like?|/sɔːt/
soul|灵魂|Music touches the soul.|/səʊl/
sound|声音；听起来|That sounds like a good plan.|/saʊnd/
source|来源；源头|We need a reliable source of information.|/sɔːs/
south|南方|The wind comes from the south.|/saʊθ/
space|空间；太空|There is no space left.|/speɪs/
spare|多余的；备用|I have a spare pen.|/speə(r)/
speak|说；演讲|Can you speak English?|/spiːk/
special|特别的|This is a special occasion.|/ˈspeʃl/
specific|具体的|Give me a specific example.|/spəˈsɪfɪk/
speech|演讲；说话|He gave a wonderful speech.|/spiːtʃ/
speed|速度|The car reached a high speed.|/spiːd/
spell|拼写|How do you spell your name?|/spel/
spend|花费|I spent two hours reading.|/spend/
spirit|精神|The team has a fighting spirit.|/ˈspɪrɪt/
split|分开；裂开|We split the cost equally.|/splɪt/
spoil|破坏；宠坏|The rain spoiled our picnic.|/spɔɪl/
spot|地点；发现|This is a popular spot.|/spɒt/
spread|传播；展开|The news spread quickly.|/spred/
spring|春天；泉|Flowers bloom in spring.|/sprɪŋ/
square|正方形；广场|The children played in the square.|/skweə(r)/
stable|稳定的|The situation is stable now.|/ˈsteɪbl/
staff|员工|The staff are very helpful.|/stɑːf/
stage|阶段；舞台|The project is in its early stage.|/steɪdʒ/
stand|站；忍受|I cannot stand the noise.|/stænd/
standard|标准|The quality meets the standard.|/ˈstændəd/
star|星星；明星|The stars are bright tonight.|/stɑː(r)/
start|开始|Let us start the meeting.|/stɑːt/
state|状态；陈述；国家|The machine is in good state.|/steɪt/
station|车站|I waited at the train station.|/ˈsteɪʃn/
stay|停留；保持|Stay here until I return.|/steɪ/
steady|稳定的|He made steady progress.|/ˈstedi/
steal|偷|Someone stole my wallet.|/stiːl/
steam|蒸汽|Steam rose from the pot.|/stiːm/
steel|钢|The bridge is made of steel.|/stiːl/
step|步骤；脚步|Take one step at a time.|/step/
stick|stick|Stick to your plan.|/stɪk/
still|仍然；静止|He is still working.|/stɪl/
stock|库存；股票|The store has a large stock.|/stɒk/
stomach|胃|My stomach hurts.|/ˈstʌmək/
stone|石头|He threw a stone into the lake.|/stəʊn/
stop|停止|The bus stopped at the station.|/stɒp/
store|商店；储存|We store data in the cloud.|/stɔː(r)/
storm|暴风雨|A storm is coming.|/stɔːm/
story|故事|She told us a interesting story.|/ˈstɔːri/
straight|直的；直接地|Go straight along this road.|/streɪt/
strange|奇怪的|I heard a strange noise.|/streɪndʒ/
strategy|策略|We need a clear strategy.|/ˈstrætədʒi/
stream|溪流；流|We crossed a small stream.|/striːm/
street|街道|He lives on Main Street.|/striːt/
strength|力量；优势|He has great physical strength.|/streŋθ/
stress|压力；强调|Stress can affect your health.|/stres/
stretch|伸展|Stretch your legs after sitting.|/stretʃ/
strict|严格的|Our teacher is strict but fair.|/strɪkt/
strike|打击；罢工|The workers went on strike.|/straɪk/
strong|强壮的|He is strong and healthy.|/strɒŋ/
struggle|挣扎；努力|She struggled to finish the race.|/ˈstrʌɡl/
student|学生|He is a college student.|/ˈstjuːdnt/
study|学习；研究|I usually study in the library.|/ˈstʌdi/
stuff|东西；填充|I left my stuff at home.|/stʌf/
stupid|愚蠢的|That was a stupid mistake.|/ˈstjuːpɪd/
style|风格|She has a unique style.|/staɪl/
subject|科目；主题；主语|My favourite subject is English.|/ˈsʌbdʒɪkt/
submit|提交|Submit your essay before Friday.|/səbˈmɪt/
subsequent|随后的|Subsequent events proved him right.|/ˈsʌbsɪkwənt/
substance|物质；实质|This is a dangerous substance.|/ˈsʌbstəns/
success|成功|Success comes from hard work and persistence.|/səkˈses/
successful|成功的|She is a successful writer.|/səkˈsesfl/
such|这样的|I have never seen such a thing.|/sʌtʃ/
sudden|突然的|There was a sudden change.|/ˈsʌdn/
suffer|遭受|He suffered from a headache.|/ˈsʌfə(r)/
sufficient|足够的|We have sufficient time.|/səˈfɪʃnt/
sugar|糖|I take sugar in my tea.|/ˈʃʊɡə(r)/
suggest|建议；表明|I suggest taking a break.|/səˈdʒest/
suit|适合；套装|This colour suits you.|/suːt/
sum|总数；总和|The sum of the numbers is ten.|/sʌm/
summary|总结|Write a summary of the article.|/ˈsʌməri/
superior|更好的；上级|This product is superior in quality.|/suːˈpɪəriə(r)/
supply|供应|The town gets its water supply from the lake.|/səˈplaɪ/
support|支持|My family supports my decision.|/səˈpɔːt/
suppose|假设；认为|I suppose you are right.|/səˈpəʊz/
sure|确定的|I am sure he will come.|/ʃʊə(r)/
surface|表面|The surface of the lake is calm.|/ˈsɜːfɪs/
surprise|惊讶；使惊讶|His answer surprised us.|/səˈpraɪz/
surround|包围|The house is surrounded by trees.|/səˈraʊnd/
survey|调查|We conducted a survey of students.|/ˈsɜːveɪ/
survive|幸存|Few plants survive the drought.|/səˈvaɪv/
suspect|怀疑|I suspect he is lying.|/səˈspekt/
suspend|暂停|The game was suspended due to rain.|/səˈspend/
sustain|维持|The company cannot sustain the loss.|/səˈsteɪn/
swallow|吞咽|He swallowed the medicine quickly.|/ˈswɒləʊ/
swear|发誓|He swore to tell the truth.|/sweə(r)/
sweep|扫|She swept the floor.|/swiːp/
sweet|甜的；亲切的|The cake is very sweet.|/swiːt/
swim|游泳|We swam in the sea.|/swɪm/
swing|摇摆|The children swung on the swing.|/swɪŋ/
switch|切换；开关|Switch off the lights before leaving.|/swɪtʃ/
symbol|符号；象征|The dove is a symbol of peace.|/ˈsɪmbl/
sympathy|同情|I expressed my sympathy to her.|/ˈsɪmpəθi/
system|系统|The system works well.|/ˈsɪstəm/
table|桌子；表格|The book is on the table.|/ˈteɪbl/
tackle|处理；应对|We must tackle the problem now.|/ˈtækl/
tag|标签|Each item has a price tag.|/tæɡ/
tail|尾巴|The dog wagged its tail.|/teɪl/
take|拿；花费；乘坐|It takes ten minutes to get there.|/teɪk/
talent|天赋；人才|She has a talent for singing.|/ˈtælənt/
talk|谈话|We had a long talk yesterday.|/tɔːk/
tall|高的|He is tall and thin.|/tɔːl/
tank|坦克；水箱|The car tank is empty.|/tæŋk/
tap|轻拍；水龙头|He tapped me on the shoulder.|/tæp/
target|目标|We must reach the sales target.|/ˈtɑːɡɪt/
task|任务|Finish the task before dinner.|/tɑːsk/
taste|味道；品尝|The soup tastes good.|/teɪst/
teach|教|She teaches English at a school.|/tiːtʃ/
teacher|老师|My teacher is very patient.|/ˈtiːtʃə(r)/
team|团队|Our team won the match.|/tiːm/
tear|眼泪；撕裂|Her eyes filled with tears.|/tɪə(r)/
technical|技术的|We need technical support.|/ˈteknɪkl/
technique|技巧|She has a good teaching technique.|/tekˈniːk/
technology|技术|Technology changes our lives.|/tekˈnɒlədʒi/
teenager|青少年|Teenagers need enough sleep.|/ˈtiːneɪdʒə(r)/
telephone|电话|I called him on the telephone.|/ˈtelɪfəʊn/
tell|告诉|Tell me the truth.|/tel/
temper|脾气；心情|He has a quick temper.|/ˈtempə(r)/
temperature|温度|The temperature is rising.|/ˈtemprətʃə(r)/
temporary|临时的|This is a temporary solution.|/ˈtemprəri/
tend|倾向于|He tends to work late.|/tend/
tender|温柔的；嫩的|She has a tender heart.|/ˈtendə(r)/
tennis|网球|They played tennis yesterday.|/ˈtenɪs/
tense|紧张的；时态|I felt tense before the exam.|/tens/
term|学期；术语；条件|The new term starts in September.|/tɜːm/
terrible|糟糕的|The weather was terrible.|/ˈterəbl/
territory|领土|The territory is vast.|/ˈterətri/
test|测试|I have a math test tomorrow.|/test/
text|文本；课文|Read the text aloud.|/tekst/
thank|感谢|Thank you for your help.|/θæŋk/
theory|理论|The theory is difficult to understand.|/ˈθɪəri/
therapy|治疗|He is in physical therapy.|/ˈθerəpi/
there|那里|Put the book over there.|/ðeə(r)/
therefore|因此|It rained; therefore we stayed in.|/ˈðeəfɔː(r)/
thing|东西；事情|There is one thing to do.|/θɪŋ/
think|认为；思考|I think he is right.|/θɪŋk/
third|第三|She finished third in the race.|/θɜːd/
thirsty|口渴的|I am thirsty after the run.|/ˈθɜːsti/
though|尽管|He is young, though experienced.|/ðəʊ/
thought|想法；思考|That is an interesting thought.|/θɔːt/
thousand|一千|There are a thousand reasons.|/ˈθaʊznd/
threat|威胁|There is a threat of rain.|/θret/
thrive|兴旺|Business thrives in the city.|/θraɪv/
throw|扔|He threw the ball to me.|/θrəʊ/
thumb|拇指|He hurt his thumb.|/θʌm/
thunder|雷|The thunder woke me up.|/ˈθʌndə(r)/
ticket|票|I bought a train ticket.|/ˈtɪkɪt/
tidy|整洁的|Keep your desk tidy.|/ˈtaɪdi/
tie|领带；系；平局|He wore a blue tie.|/taɪ/
tight|紧的|The shoes are too tight.|/taɪt/
time|时间；次数|Do you have time to talk?|/taɪm/
tiny|极小的|The baby has tiny hands.|/ˈtaɪni/
tip|小贴士；尖端；小费|Here is a useful tip.|/tɪp/
tire|使疲倦；轮胎|The long walk tired us.|/ˈtaɪə(r)/
title|标题；头衔|What is the title of the book?|/ˈtaɪtl/
toast|吐司；祝酒|I had toast for breakfast.|/təʊst/
today|今天|Today is Monday.|/təˈdeɪ/
together|一起|We work together as a team.|/təˈɡeðə(r)/
tomorrow|明天|I will call you tomorrow.|/təˈmɒrəʊ/
tone|语气；音调|His tone was friendly.|/təʊn/
tonight|今晚|We will watch a film tonight.|/təˈnaɪt/
too|也；太|It is too late now.|/tuː/
tool|工具|A dictionary is a useful tool.|/tuːl/
tooth|牙齿|Brush your teeth twice a day.|/tuːθ/
top|顶部；最佳的|She is at the top of her class.|/tɒp/
topic|话题|What is the topic of the essay?|/ˈtɒpɪk/
total|总的；总数|The total cost is 100 yuan.|/ˈtəʊtl/
touch|触摸；感动|Do not touch the hot pan.|/tʌtʃ/
tough|艰难的；坚韧的|It was a tough decision.|/tʌf/
tour|旅行；参观|We took a tour of the city.|/tʊə(r)/
tourist|游客|Many tourists visit this place.|/ˈtʊərɪst/
toward|朝；向|He walked toward the door.|/təˈwɔːd/
tower|塔|There is a clock tower in the square.|/ˈtaʊə(r)/
town|城镇|He lives in a small town.|/taʊn/
trace|痕迹；追踪|There is no trace of him.|/treɪs/
track|轨道；跟踪；跑道|We followed the track in the snow.|/træk/
trade|贸易；交易|Trade between the countries is growing.|/treɪd/
tradition|传统|It is a long tradition.|/trəˈdɪʃn/
traffic|交通|There is heavy traffic today.|/ˈtræfɪk/
train|火车；训练|She trains hard for the race.|/treɪn/
transfer|转移；转让|He transferred to another school.|/trænsˈfɜː(r)/
transform|转变|The Internet transformed communication.|/trænsˈfɔːm/
translate|翻译|Translate this sentence into Chinese.|/trænzˈleɪt/
transport|运输|Public transport is convenient.|/ˈtrænspɔːt/
trap|陷阱|The animal was caught in a trap.|/træp/
travel|旅行|Traveling broadens your horizons.|/ˈtrævl/
treat|对待；治疗|We should treat others equally.|/triːt/
treatment|治疗；对待|The treatment was effective.|/ˈtriːtmənt/
tremendous|巨大的|The response was tremendous.|/trəˈmendəs/
trend|趋势|There is a growing trend.|/trend/
trial|试验；审判|The new drug is in trial.|/ˈtraɪəl/
tribe|部落|The tribe has its own language.|/traɪb/
trick|技巧；欺骗|He played a trick on his friend.|/trɪk/
trip|旅行|We had a trip to the beach.|/trɪp/
triumph|胜利|It was a great triumph.|/ˈtraɪəmf/
trouble|麻烦|I am in trouble now.|/ˈtrʌbl/
true|真的|Is the story true?|/truː/
trust|信任|I trust you completely.|/trʌst/
truth|真相|Tell me the truth.|/truːθ/
try|尝试|Try again and you will succeed.|/traɪ/
tube|管子；地铁|The medicine is in a tube.|/tjuːb/
tune|曲调；调整|She hummed a familiar tune.|/tjuːn/
turn|转动；轮流|Turn left at the corner.|/tɜːn/
twin|双胞胎之一|They are twin brothers.|/twɪn/
two|二|I have two questions.|/tuː/
typical|典型的|This is a typical example.|/ˈtɪpɪkl/
ultimate|最终的|The ultimate goal is clear.|/ˈʌltɪmət/
unable|不能的|He was unable to attend.|/ʌnˈeɪbl/
uncle|叔叔|My uncle lives in Beijing.|/ˈʌŋkl/
under|在……下面；低于|The cat is under the table.|/ˈʌndə(r)/
understand|理解|I understand the problem now.|/ˌʌndəˈstænd/
undertake|承担|She undertook the project alone.|/ˌʌndəˈteɪk/
unfortunately|不幸地|Unfortunately, it rained.|/ʌnˈfɔːtʃənətli/
uniform|制服；统一的|The students wear uniforms.|/ˈjuːnɪfɔːm/
unique|独特的|Each person is unique.|/juˈniːk/
unit|单位；单元|We studied the first unit.|/ˈjuːnɪt/
unite|联合|The two groups united.|/juˈnaɪt/
universal|普遍的|This is a universal truth.|/ˌjuːnɪˈvɜːsl/
universe|宇宙|The universe is vast.|/ˈjuːnɪvɜːs/
university|大学|She studies at a university.|/ˌjuːnɪˈvɜːsəti/
unknown|未知的|The cause is still unknown.|/ʌnˈnəʊn/
unless|除非|I will not go unless you come.|/ənˈles/
unlike|不像|Unlike his brother, he is quiet.|/ʌnˈlaɪk/
until|直到|Wait until I return.|/ənˈtɪl/
unusual|不寻常的|It is an unusual situation.|/ʌnˈjuːʒuəl/
up|向上|Look up at the sky.|/ʌp/
update|更新|Please update the file.|/ˌʌpˈdeɪt/
upon|在……之上|We decided upon a plan.|/əˈpɒn/
upper|上面的|She lives on the upper floor.|/ˈʌpə(r)/
upset|心烦的|He was upset about the news.|/ʌpˈset/
urban|城市的|Urban life is fast-paced.|/ˈɜːbən/
urge|敦促；冲动|He urged us to leave early.|/ɜːdʒ/
use|使用|Can I use your phone?|/juːz/
useful|有用的|This is a useful tip.|/ˈjuːsfl/
usual|通常的|I arrived at the usual time.|/ˈjuːʒuəl/
usually|通常|I usually get up at six.|/ˈjuːʒuəli/
vacant|空的|There is a vacant room.|/ˈveɪkənt/
vacation|假期|We went on vacation in July.|/vəˈkeɪʃn/
vague|模糊的|The answer was vague.|/veɪɡ/
valid|有效的|The ticket is still valid.|/ˈvælɪd/
value|价值；重视|I value your friendship.|/ˈvæljuː/
vanish|消失|The mist vanished in the sun.|/ˈvænɪʃ/
variety|多样性|There is a variety of choices.|/vəˈraɪəti/
various|各种各样的|The shop sells various goods.|/ˈveəriəs/
vary|变化|Prices vary from shop to shop.|/ˈveəri/
vast|巨大的|The desert is vast.|/vɑːst/
vegetable|蔬菜|Eat more vegetables.|/ˈvedʒtəbl/
vehicle|车辆|The road is full of vehicles.|/ˈviːəkl/
venture|冒险；企业|The business venture was risky.|/ˈventʃə(r)/
verbal|口头的|He gave a verbal promise.|/ˈvɜːbl/
verify|核实|Please verify the facts.|/ˈverɪfaɪ/
version|版本|This is the latest version.|/ˈvɜːʃn/
vessel|船；容器|A vessel sailed into the port.|/ˈvesl/
veteran|老手；退伍军人|He is a veteran teacher.|/ˈvetərən/
victim|受害者|He was a victim of the fraud.|/ˈvɪktɪm/
victory|胜利|The team celebrated the victory.|/ˈvɪktəri/
view|看法；景色|In my view, the plan is good.|/vjuː/
viewer|观看者|The show has many viewers.|/ˈvjuːə(r)/
village|村庄|He grew up in a small village.|/ˈvɪlɪdʒ/
violent|暴力的|The storm was violent.|/ˈvaɪələnt/
virtual|虚拟的|He took a virtual tour of the museum.|/ˈvɜːtʃuəl/
virtue|美德|Patience is a virtue.|/ˈvɜːtʃuː/
visible|可见的|The stars are visible tonight.|/ˈvɪzəbl/
vision|视力； vision|She has excellent vision.|/ˈvɪʒn/
visit|拜访；参观|We visited the museum.|/ˈvɪzɪt/
vital|至关重要的|Sleep is vital to health.|/ˈvaɪtl/
vivid|生动的|She gave a vivid description.|/ˈvɪvɪd/
vocal|发声的；直言的|He was vocal about his views.|/ˈvəʊkl/
voice|声音|She has a beautiful voice.|/vɔɪs/
vote|投票|We voted on the new rule.|/vəʊt/
voyage|航行|The voyage lasted a month.|/ˈvɔɪɪdʒ/
wage|工资|He earns a weekly wage.|/weɪdʒ/
wait|等待|Please wait for me.|/weɪt/
wake|醒来|I wake up at six every day.|/weɪk/
walk|走；散步|We walked along the river.|/wɔːk/
wall|墙|There is a picture on the wall.|/wɔːl/
wallet|钱包|He lost his wallet.|/ˈwɒlɪt/
wander|漫步|We wandered through the old town.|/ˈwɒndə(r)/
want|想要|I want to learn English well.|/wɒnt/
war|战争|The war ended in 1945.|/wɔː(r)/
warm|温暖的|It is warm in spring.|/wɔːm/
warn|警告|The doctor warned him to rest.|/wɔːn/
wash|洗|Wash your hands before eating.|/wɒʃ/
waste|浪费|Do not waste water.|/weɪst/
watch|观看；手表|I watch the news every night.|/wɒtʃ/
water|水|Drink plenty of water.|/ˈwɔːtə(r)/
wave|波浪；挥手|She waved goodbye to us.|/weɪv/
way|方法；路|This is the best way to learn.|/weɪ/
weak|虚弱的|He is weak after the illness.|/wiːk/
wealth|财富|Health is greater than wealth.|/welθ/
weapon|武器|The soldiers carried weapons.|/ˈwepən/
wear|穿；佩戴|She wears glasses.|/weə(r)/
weather|天气|The weather is pleasant today.|/ˈweðə(r)/
week|星期|I will see you next week.|/wiːk/
weekend|周末|We went hiking on the weekend.|/ˌwiːkˈend/
weigh|称重；权衡|He weighs 70 kilograms.|/weɪ/
weight|重量|He lost some weight.|/weɪt/
welcome|欢迎|Welcome to our school.|/ˈwelkəm/
welfare|福利|The company cares about welfare.|/ˈwelfeə(r)/
well|好；健康的|She speaks English well.|/wel/
west|西方|The sun sets in the west.|/west/
wet|湿的|The ground is wet after rain.|/wet/
whatever|无论什么|Whatever you decide is fine.|/wɒtˈevə(r)/
wheel|轮子|The wheel came off.|/wiːl/
when|何时；当……时|When will you arrive?|/wen/
whenever|无论何时|Call me whenever you need help.|/wenˈevə(r)/
where|哪里|Where do you live?|/weə(r)/
wherever|无论哪里|I can sleep wherever there is space.|/weərˈevə(r)/
whether|是否|I do not know whether he will come.|/ˈweðə(r)/
which|哪一个|Which book do you want?|/wɪtʃ/
while|当……时；一会儿|I read while waiting.|/waɪl/
whisper|低语|She whispered in my ear.|/ˈwɪspə(r)/
white|白色的|The snow is white.|/waɪt/
who|谁|Who is that man?|/huː/
whole|整个的|I read the whole book.|/həʊl/
whom|谁（宾格）|Whom did you meet?|/huːm/
whose|谁的|Whose bag is this?|/huːz/
why|为什么|Why are you late?|/waɪ/
wide|宽的|The road is wide.|/waɪd/
widespread|广泛的|The rain caused widespread damage.|/ˈwaɪdspred/
wife|妻子|His wife is a doctor.|/waɪf/
wild|野生的；狂野的|Wild animals live in the forest.|/waɪld/
will|将；意愿|I will help you.|/wɪl/
willing|愿意的|He is willing to help.|/ˈwɪlɪŋ/
win|赢|Our team won the game.|/wɪn/
wind|风；缠绕|The wind is strong today.|/wɪnd/
window|窗户|Open the window for fresh air.|/ˈwɪndəʊ/
wine|酒|France is famous for its wine.|/waɪn/
wing|翅膀|The bird spread its wings.|/wɪŋ/
winner|获胜者|She is the winner of the contest.|/ˈwɪnə(r)/
winter|冬天|Winter is cold here.|/ˈwɪntə(r)/
wisdom|智慧|Wisdom comes with experience.|/ˈwɪzdəm/
wise|明智的|That was a wise choice.|/waɪz/
wish|希望；祝愿|I wish you good luck.|/wɪʃ/
with|和；用|I went there with my friend.|/wɪð/
withdraw|撤回；取款|He withdrew some money.|/wɪðˈdrɔː/
within|在……之内|Finish it within an hour.|/wɪˈðɪn/
without|没有|I cannot live without water.|/wɪˈðaʊt/
witness|证人；目击|He witnessed the accident.|/ˈwɪtnəs/
woman|女人|That woman is my teacher.|/ˈwʊmən/
wonder|想知道；奇迹|I wonder if he will come.|/ˈwʌndə(r)/
wonderful|精彩的|We had a wonderful time.|/ˈwʌndəfl/
wood|木头|The table is made of wood.|/wʊd/
wool|羊毛|This sweater is made of wool.|/wʊl/
word|词；话|Look up the word in the dictionary.|/wɜːd/
work|工作；奏效|I work from nine to five.|/wɜːk/
worker|工人|He is a factory worker.|/ˈwɜːkə(r)/
world|世界|The world is changing fast.|/wɜːld/
worry|担心|Do not worry about the exam.|/ˈwʌri/
worse|更糟的|The weather got worse.|/wɜːs/
worth|值得的|The book is worth reading.|/wɜːθ/
would|将会|Would you like some tea?|/wʊd/
wound|伤口|The wound is healing.|/wuːnd/
write|写|She writes stories.|/raɪt/
writer|作家|He is a famous writer.|/ˈraɪtə(r)/
wrong|错误的|There is something wrong.|/rɒŋ/
yard|院子|The children played in the yard.|/jɑːd/
year|年|I have lived here for a year.|/jɪə(r)/
yellow|黄色的|She has a yellow umbrella.|/ˈjeləʊ/
yes|是的|Yes, I agree.|/jes/
yesterday|昨天|I saw him yesterday.|/ˈjestədeɪ/
yet|还；然而|I have not finished yet.|/jet/
yield|产生；屈服|The land yields a good harvest.|/jiːld/
young|年轻的|He is still young.|/jʌŋ/
youth|青年|Youth is a time for learning.|/juːθ/
zero|零|The temperature is zero.|/ˈzɪərəʊ/
zone|区域|This is a no-parking zone.|/zəʊn/
"""


def _build():
    bank, phonetics = {}, {}
    for line in _RAW.strip().splitlines():
        parts = line.split("|")
        if len(parts) < 2:
            continue
        word = parts[0].strip().lower()
        meaning = parts[1].strip()
        if not word or not meaning or word in bank:
            continue
        example = parts[2].strip() if len(parts) > 2 else ""
        phonetic = parts[3].strip() if len(parts) > 3 else ""
        bank[word] = (meaning, example)
        if phonetic:
            phonetics[word] = phonetic
    return bank, phonetics


WORD_BANK, PHONETICS_EXTENDED = _build()

