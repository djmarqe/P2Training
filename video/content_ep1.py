# Slide content for episode 1, The test and the math. Same shape as the episodes in content.py.
# Every fact is taken from the episode script. Run this file to check the anchors.

EP1 = dict(
 slug='ep1-the-test-and-the-math', num=1, title='The test and the math',
 sub='How the test works, the five question formats, margin, discounts, decimals, safety',
 sections=[(0,'The test',''),(8,'Where the points are','75 scored questions'),(12,'Question formats','Five formats'),
           (24,'Test-day tactics',''),(28,'The math','General operations'),
           (50,'Safety, security and paperwork','General operations'),(56,'Quick-fire review',''),(72,'Up next','')],
 teach=[
  (2,3,'The test at a glance',[
    ('Eighty-five questions','85 questions, 90 minutes, on a computer'),
    ('Ten of those','10 of those 85 questions do not count'),
    ("They're research questions",'Research questions, mixed in with no marking'),
    ('So your score comes','Your score comes from 75 questions')]),
  (4,5,'Answer every question',[
    ('Which means you answer','Answer every single question'),
    ('There is no penalty','There is no penalty for guessing'),
    ('A blank is','A blank is a guaranteed zero. A guess is a one in four shot at minimum'),
    ('Never leave','Never leave one blank')]),
  (6,7,'Passing and certification',[
    ("ASE doesn't publish","ASE doesn't publish a fixed passing score"),
    ('roughly seventy percent','Treat roughly 70% as the realistic target'),
    ('You also need two years','Certification also needs two years of parts experience'),
    ('training can substitute','Training can substitute for up to one of those years'),
    ('The certification is good','The certification is good for five years')]),
  (8,9,'The big three',[
    ('Seven content areas','Seven content areas'),
    ("they're eighty-one percent",'The big three are 81% of the test'),
    ('Vehicle systems knowledge is','Vehicle systems knowledge: 40 of 75 questions, 53%'),
    ('Customer relations and sales skills is','Customer relations and sales skills: 11 questions, 15%'),
    ('General operations, which','General operations, mostly math and safety: 10 questions, 13%')]),
  (10,11,'The four small areas',[
    ('Catalog and information systems','Catalog and information systems: 6'),
    ('Vehicle identification, three','Vehicle identification: 3'),
    ('Inventory management, three','Inventory management: 3'),
    ('Merchandising, two','Merchandising: 2'),
    ('Those four areas together','Together, only 14 questions'),
    ('you over-study','Short on study time? Over-study vehicle systems and math')]),
  (12,13,'Five question formats',[
    ('Five formats','Five formats, and the traps are predictable'),
    ('First is the plain direct','1. The plain direct question'),
    ('Stem, four choices','Stem, four choices, one right answer'),
    ("That's most of the test","That's most of the test")]),
  (14,15,'2. The EXCEPT question',[
    ('The stem contains','The stem has the word EXCEPT in capital letters'),
    ('the test actually warns','The test warns you: this question is not like the others'),
    ('Three of the four','Three of the four choices are true. Hunt for the false one'),
    ('The trick is','Read it as: which of these is NOT?'),
    ('People blow these',"Don't pick the first true thing you see")]),
  (16,17,'3. Parts Specialist A and B',[
    ('Two statements','Two statements, then four options'),
    ('A only, B only','A only, B only, both, or neither'),
    ('Judge each statement','Judge each statement on its own before you look at the options'),
    ('If a statement is mostly','Mostly right with one wrong word is wrong'),
    ('both and neither are correct','Both and neither are correct far more often than people expect')]),
  (18,19,'The trap, a real example',[
    ('A customer objects','A customer objects to the price of a premium product'),
    ('Specialist A says','A: explain the features and benefits'),
    ('Specialist B says','B: tell the customer the cheaper option may not be as safe'),
    ('You never tell','Never tell a customer that anything your store sells is unsafe'),
    ('So A is true','A is true, B is false. The answer is A only')]),
  (20,21,'4. Most likely and least likely',[
    ('All four answers','All four answers might be technically possible'),
    ("You're ranking",'You are ranking probability, not truth'),
    ('Pick the everyday','Pick the everyday, common-sense counter answer')]),
  (22,23,'5. Illustration questions',[
    ('A drawing of a part','A drawing of a part. Identify it, or a feature of it'),
    ('On P2 these lean','Sensors, fastener head markings, fitting types, brake and suspension parts, catalog diagrams'),
    ('Sometimes they ask you to count','Sometimes you count things, like how many rubber hangers an exhaust needs'),
    ('count the callouts','Count the callouts on the picture, not the lines in the parts table'),
    ('One part number','One part number can appear at three different mounting points')]),
  (24,25,'Three test-day tactics',[
    ('One, read the stem','1. Read the stem twice before you look at the answers'),
    ('especially anything','Especially anything with EXCEPT, NOT, LEAST or ALL'),
    ('Two, cover','2. Cover the choices and predict the answer first'),
    ('Three, and this','3. Do not change an answer on review without a concrete reason'),
    ('Your first instinct','Your first instinct is usually better than your second')]),
  (26,27,'Timing',[
    ('Ninety minutes over','90 minutes over 85 questions is about 63 seconds each'),
    ('The identification questions','Identification questions go fast and buy you time for the math'),
    ('Flag anything','Flag anything that takes more than a minute and move on'),
    ('no calculator','No calculator is allowed. The math is done by hand'),
    ('Practice it by hand','Practice it by hand now')]),
  (28,29,'Margin versus markup',[
    ('This is the number one trap','The number one trap in general operations'),
    ('Gross profit is','Gross profit is selling price minus cost'),
    ('Markup is profit','Markup is profit divided by cost'),
    ('Margin is profit','Margin is profit divided by selling price')]),
  (30,31,'Same part, two answers',[
    ('A part costs','A part costs $30 and sells for $60. Profit is $30'),
    ('Thirty divided by the cost','$30 divided by the $30 cost is 100%. That is markup'),
    ('Thirty divided by the selling','$30 divided by the $60 selling price is 50%. That is margin'),
    ('Same part','Same part, same numbers, two different answers'),
    ('If the question says','Asked for gross profit margin? 100% is wrong')]),
  (32,33,'Remember it, then find the price',[
    ('Margin is on the money','Margin is on the money that comes in: selling price'),
    ('Markup is what you add','Markup is what you add to cost'),
    ('you divide','Given cost and a target margin, you divide'),
    ('Cost divided by one minus','Cost divided by one minus the margin'),
    ('Forty-eight divided by','$48 cost, 40% margin: $48 divided by 0.6 is $80')]),
  (34,35,'Given a markup instead',[
    ('Then you multiply','Given a markup, you multiply'),
    ('Cost times one plus','Cost times one plus the markup'),
    ('Forty-eight dollars with','$48 with a 40% markup: $48 times 1.4 is $67.20'),
    ('Notice that sixty-seven','$67.20 is always one of the wrong answers on a margin question'),
    ('If you see it','Feels right? Check which word the question used')]),
  (36,37,'Discounts',[
    ('A twenty percent discount','A 20% discount means you pay 80%. Multiply by 0.8'),
    ('stacked discounts multiply','Stacked discounts multiply. They never add'),
    ('Twenty percent off and then','20% off and then 10% off is not 30% off'),
    ("It's point eight times",'0.8 times 0.9 is 0.72'),
    ("That's a twenty-eight",'That is a 28% total discount')]),
  (38,39,'Discount example',[
    ('One hundred fifty dollar','$150 item, 20% off then 10% off'),
    ('One fifty times','$150 times 0.8 is $120'),
    ('One twenty times','$120 times 0.9 is $108'),
    ('The customer pays','The customer pays $108'),
    ('The trap answer','The trap answer is $105, from adding the discounts to 30%')]),
  (40,41,'Battery value questions',[
    ('Four batteries','Four batteries, four prices, four warranty lengths'),
    ('Divide price by months','Divide price by months of warranty to get cost per month'),
    ('the lowest cost per month wins','The lowest cost per month wins, regardless of the sticker price'),
    ('Eighty-nine ninety-five','$89.95 with a 36 month warranty is $2.50 a month'),
    ('One seventy-nine','$179.95 with an 84 month warranty is $2.14 a month'),
    ('The most expensive battery','The most expensive battery is the best value')]),
  (42,43,'Eighths and sixteenths, cold',[
    ('One eighth is','1/8 is 0.125.   1/4 is 0.25'),
    ('Three eighths is','3/8 is 0.375.   1/2 is 0.5'),
    ('Five eighths is','5/8 is 0.625.   3/4 is 0.75'),
    ('one sixteenth is','1/16 is 0.0625'),
    ('so three sixteenths','3/16 is 0.1875.   5/16 is 0.3125'),
    ('If they ask you','5/8 is 0.625. Wrong answers look similar, like 0.58 and 0.85')]),
  (44,45,'Conversions',[
    ('One inch is','1 inch is 25.4 millimeters'),
    ('One quart is','1 quart is 0.946 liters'),
    ('One gallon is three','1 gallon is 3.785 liters'),
    ('One foot pound','1 foot pound is 1.356 newton meters'),
    ('One psi is','1 psi is 6.895 kilopascals'),
    ('One gallon is four','7 quarts of oil: one gallon is four quarts, so one gallon plus three quarts')]),
  (46,47,'Bearing undersizes',[
    ('Engine bearings come','Engine bearing undersizes are in thousandths of an inch'),
    ('Point zero one zero is','0.010 is ten thousandths'),
    ('Point zero two zero is twenty','0.020 is twenty thousandths. Those are the common ones'),
    ('Point zero zero zero two','0.0002, 0.002, 0.020 and 0.200 are four different parts'),
    ('twenty thousandths is point','Twenty thousandths is 0.020. Count the places')]),
  (48,49,'Micrometers',[
    ('Three parts to a reading','Three parts to a reading'),
    ('The number on the sleeve','The number on the sleeve'),
    ('plus the lines on the barrel','Plus the lines on the barrel, 25 thousandths each'),
    ('plus the thimble reading','Plus the thimble reading, in thousandths'),
    ('So point two seven five','0.275 on the sleeve plus 12 on the thimble is 0.287'),
    ('A dial caliper','A dial caliper reads to a thousandth too')]),
  (50,51,'Safety',[
    ('The safety data sheet','The safety data sheet: 16 standard sections'),
    ('one for every hazardous','One for every hazardous chemical. Provide one to anyone who asks'),
    ('Flammables go','Flammables go in an approved cabinet'),
    ('Used oil, used antifreeze','Used oil, used antifreeze and old batteries go to approved recycling, never down a drain'),
    ('Battery acid is','Battery acid is neutralized with baking soda'),
    ('lift with your knees','Lift with your knees, not your back')]),
  (52,53,'Security: the classic fraud patterns',[
    ('A return with no receipt','A return with no receipt and a story'),
    ('A high-dollar order','A high-dollar order of wheels or electronics, card not present, picked up by a third party'),
    ('A wholesale phone order',"A wholesale phone order from an account you can't verify"),
    ('If a question describes','Any one of those should raise the flag')]),
  (54,55,'The purchase order',[
    ('A purchase order comes','A purchase order comes from the buyer'),
    ("It's the customer's written","The customer's written authorization to buy specific quantities at specified prices"),
    ('Sellers ask for them','Sellers ask for them from commercial accounts'),
    ('It is not a shipping','Not a shipping confirmation. That is a packing slip'),
    ("It's not a return",'Not a return authorization'),
    ('Buyer, authorization, purchase','Buyer, authorization, purchase')]),
 ],
 section_cards=[], practice=[],
 quick=(56,71),
 quick_fix={56:'Margin',61:'Multiply the remainders. 20 and 10 is 0.8 times 0.9',65:'0.020',67:'0.625',69:'75. Answer all 85'},
 outro=(72,'Next episode: The counter',[(None,72,'Customers, catalogs, inventory, and the VIN'),
        ('thirty-four percent',72,'34% of the test in one episode'),('most of it is common sense',72,'Mostly common sense, if you know the rules')]),
)

if __name__=='__main__':   # every anchor is in its turn, and bullets are in spoken order
    import os,re
    md=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','podcast',EP1['slug']+'.md')
    T=[m.group(2) for m in (re.match(r'^([ZD]):\s*(.*)$',l.rstrip('\n')) for l in open(md,encoding='utf-8')) if m]
    for at,src,title,bl in EP1['teach']:
        pos=[T[src].find(a) for a,_ in bl]
        assert min(pos)>=0 and pos==sorted(pos),(title,pos)
    for anc,src,_ in EP1['outro'][2]: assert anc is None or anc in T[src],anc
    print('anchors ok:',len(EP1['teach']),'slides,',sum(len(b) for *_,b in EP1['teach']),'bullets')
