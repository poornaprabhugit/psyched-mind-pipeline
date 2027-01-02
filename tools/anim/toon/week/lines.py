# approved scripts, one (who, text) per line; '#x' ids are set where the page needs them
S={
'gray':[('M',"Which square is darker? A, or B?"),('A',"A! I'd bet my lunch."),('M',"Last chance!"),('M',"#three"),('M',"#two"),('M',"#one"),('M',"Now I hide the rest."),('A',"They're... the same?"),('M',"Exactly the same gray! B sits in a shadow. Your brain corrects for that, so you see it lighter."),('A',"So my brain edits what I see?"),('M',"And it doesn't tell you."),('A',"It also owes me lunch!")],
'ark':[('M',"Quick! How many animals of each kind did Moses take on the ark?"),('A',"Two!"),('M',"Are you sure?"),('M',"#three"),('M',"#two"),('M',"#one"),('A',"Two! Everybody knows that."),('M',"It was Noah."),('A',"You said Moses!"),('M',"I did! In one study, people fell for questions like this about half the time, even when they knew the right answer."),('A',"Why?"),('M',"One idea: Moses sounds close enough, so your brain lets it slide."),('A',"That's how I read contracts!")],
'seven':[('M',"Pick a number, zero to nine! First one in your head."),('A',"Got it!"),('M',"Don't change it!"),('M',"#three"),('M',"#two"),('M',"#one"),('M',"Seven!"),('A',"Have you been in my phone?"),('M',"About twenty-eight percent of people said seven. By pure chance, it would be ten."),('A',"Why seven?"),('M',"One idea: zero, one, and five feel too obvious. Seven feels random."),('A',"So I was original... like everybody else!")],
'pen':[('M',"Grab a pen, and cross these two fingers."),('A',"Like this?"),('M',"Eyes closed! Touch the pen right where they cross. How many pens?"),('A',"Two!"),('M',"Open your eyes!"),('A',"One? Where did the other one go?"),('M',"The outsides of your fingers are touching it. Those usually touch two different things, so your brain says two."),('A',"Who found this?"),('M',"Aristotle wrote about it, over two thousand three hundred years ago."),('A',"And nobody told me?")],
'table':[('M',"Which table is longer? Left, or right?"),('A',"Left! That's a runway."),('M',"#three"),('M',"#two"),('M',"#one"),('M',"Now I take this tabletop, turn it... and drop it on the other one."),('A',"It fits?"),('M',"Perfectly! Same shape, same size."),('A',"But it still looks longer!"),('M',"It will, even now that you know. One reason: your brain sees a real table going back into space, and stretches it."),('A',"So my couch will fit!"),('M',"Please, measure it.")],
'bear':[('M',"For five seconds, don't think of a white bear. Go!"),('A',"Easy! Pizza. Pizza. Pizza... with a bear."),('M',"That's one!"),('A',"He's eating my pizza!"),('M',"In one experiment, people tried this for five minutes. The bear came back about once a minute."),('A',"So how do I stop?"),('M',"Think of one other thing instead. In the study, a red car helped later on."),('A',"Okay. Red car... The bear is driving!")],
}
L=[l.split('|',1) for l in """M0A|Maya! Somebody stole my year.
M|To find out why time seems to speed up, researchers dropped people off a tower.
A|They what?
M|Into a net! And what they found can help you get your next year back. It's mostly not about your age.
A|When I was ten, one summer lasted about four years. Last year lasted six weeks!
M|So here's a quick one for you, too. Your last ten years: slow, or fast? Hold on to your answer.
#age
M|Researchers asked almost two thousand adults, from sixteen to eighty: how fast does time go for you?
A|And the older ones said fast.
M|Everybody said fast! Even the young ones. For this week, this month, this year, age made almost no difference.
A|Almost?
M|One question was different. How fast did the last ten years go? There, older people did say faster. But age explained only about four percent of the differences between people.
A|Four? I've been blaming my birthdays for years!
M|Something else mattered more for how fast time feels. Feeling rushed.
A|Sorry, I don't have time for that.
M|Exactly! It doesn't prove that rushing speeds up time. But it's a better clue than your birthday.
#tuesday
M|Clue two is your Tuesday.
A|Which one?
M|That's the clue.
A|Alarm, coffee, bus, screen, same sandwich. Oh no.
M|In one experiment, people searched rows of numbers for two minutes. One group looked for the same number every time. The other group got a new number on every row.
A|Same two minutes?
M|Same two minutes! Afterward, they marked how long it had felt. The group with the changing numbers remembered it as about thirty percent longer.
A|So my year is short because it's all one sandwich.
M|One idea is that, when you look back, you judge time partly by how much changed. The fortieth identical Tuesday doesn't add much.
#vacation
A|Two minutes isn't a year, though.
M|True! So they also asked people who were checking out of a resort. Split your vacation into three parts. Which part felt shortest?
A|The end! It always flies.
M|About half said the end. Only about one in eight said the beginning.
A|Because on day one, everything is new! Where's the pool? Who's that guy? Why is he in my chair?
M|And by day three?
A|His name is Gary. We don't talk.
M|It was only forty-one guests, and the end of a vacation is different for other reasons, too. But it points the same way.
#fall
A|Okay. The tower. Tell me about the tower!
M|People dropped for about two and a half seconds. Then they estimated how long it took. Their own fall felt about a third longer than other people's falls.
A|So it was slow motion! Like in the movies!
M|Here's the twist. On the way down, they looked at a screen with numbers flashing too fast to read. If time had really slowed down, they could have read them.
A|And?
M|They couldn't! Time didn't slow down. It only seemed longer when they remembered it.
A|So I can't stretch time. But I can stretch the memory!
M|That's the idea. It was a very small group, but I love that line.
A|Then subscribe, because I've got about one good line a year.
#catch
A|Great! So I do something new every day, and I live forever.
M|One catch. Routine does the opposite while you're in it. When people knew they'd be timing the task, the boring version felt longer.
A|So a boring meeting takes forever...
M|And then leaves nothing behind.
A|That's the worst deal in history!
M|And good times can still feel fast. So maybe the goal isn't a slow year. It's a full one.
#try
M|So here's one small thing to try today. Before bed, write one line: what was different about today?
A|And if nothing was?
M|Then you know what tomorrow needs. A new street, a new lunch, a new person. It's an idea built on these studies, not a tested cure.
A|Monday: took a new way home. Tuesday: still walking home. Wednesday: met Gary.
M|See? Long week!
A|Longest week of my life!
M|So, your last ten years: slow, or fast? Tell us below. And send this to the friend who says: wait, it's January already?
A|I found my year, by the way.
M|Where was it?
A|Tuesdays.""".split('\n')]
L[0][0]='A'
LONG=[];ch='start'
for l in L:
    if l[0][0]=='#':ch=l[0][1:];continue
    LONG.append((l[0],l[1],ch))

S['long']=[(a,b) for a,b,c in LONG]
CH=[c for a,b,c in LONG]
