"""Single source of truth for the narration of the logarithm film (working title: "42 Folds to the Moon").

Original script. Every sentence has a stable id. Inline markers [[tag]] precede the spoken word that triggers a
visual (word-level cue). tools/build_script.py turns this into script.md, captions.srt and audio/timing.json
(planned timing). When the real narration exists, tools/force_align.py (copied from derivative_x3_cube) measures
every word and the film re-locks to the voice. Numbers are written as spoken. Values: tools/verify_math.py.

Fields: (id, text, pause_before_seconds, kind)   kind: 'hook' brisk | 'body' normal
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "paper to the Moon: bet, payoff, promise", [
        ("h1", "[[sheet]]One sheet of paper. [[tenth]]A tenth of a millimetre thick.", 0.30, "hook"),
        ("h2", "[[f1]]Fold it: two layers. [[f2]]Again: four. [[f3]]Again: eight.", 0.25, "hook"),
        ("h3", "How many folds until the stack [[moon]]reaches the Moon?", 0.30, "hook"),
        ("h4", "[[thousand]]A thousand? [[million]]A million? [[guess]]Lock in your guess.", 0.25, "hook"),
        ("h5", "[[f23]]By fold twenty-three, it is taller than the tallest building on Earth.", 1.20, "hook"),
        ("h6", "[[f27]]Twenty-seven: it is above the airliners.", 0.20, "hook"),
        ("h7", "[[f32]]Thirty-two: it passes the Space Station.", 0.20, "hook"),
        ("h8", "And at fold [[f42]]forty-two, it reaches [[moonhit]]the Moon.", 0.25, "hook"),
        ("h9", "[[real]]Real paper gives up after about a dozen folds. [[arith]]The arithmetic never does.", 0.70, "hook"),
        ("h10", "[[islog]]That forty-two is a logarithm, and it answers one question: [[howmany]]how many times?", 0.40, "hook"),
        ("h11", "By the end, you will find numbers like that [[head]]in your head, and see why [[quake]]earthquakes, "
                "[[ears]]your ears and [[money]]your savings all count the same way.", 0.30, "hook"),
    ]),
    ("CH1", "the backward question", [
        ("c1", "[[fwd]]Start forward. [[two]]Two, times two, times two, is [[eight]]eight.", 0.80, "body"),
        ("c2", "We write it [[power]]two to the power three: three folds, eight layers.", 0.35, "body"),
        ("c3", "A logarithm runs [[back]]the same machine backwards. Here are eight layers. "
               "[[howfolds]]How many folds made them?", 0.40, "body"),
        ("c4", "[[three]]Three. Written: [[logform]]log, base two, of eight, equals three.", 0.45, "body"),
        ("c5", "Every logarithm has three parts. [[base]]The base is what you multiply by. "
               "[[target]]The target is where you want to end up. [[count]]The answer is how many times.", 0.40, "body"),
        ("c6", "[[ex10]]Log base ten of a thousand: ten, times ten, times ten. [[ex10a]]Three.", 0.45, "body"),
        ("c7", "[[ex3]]Log base three of eighty-one: fold the paper in thirds, four times. "
               "[[layers81]]Eighty-one layers. [[ex3a]]Four.", 0.35, "body"),
        ("c8", "[[ex5]]Log base five of five: one step gets you there. [[ex5a]]One.", 0.35, "body"),
        ("c9", "Now a strange one: [[log1]]the log of one.", 0.50, "body"),
        ("c10", "How many folds turn one sheet into one sheet? [[none]]None. The log of one is [[zero]]zero, "
                "in every base.", 0.35, "body"),
        ("c11", "And log base two of [[eighth]]one eighth? Do not fold. [[cut]]Cut. Halve the sheet three times "
                "and you are holding an eighth. [[minus3]]Minus three.", 0.45, "body"),
        ("c12", "So picture a [[ruler]]ruler. [[one0]]One sits at zero. [[right]]Each step right multiplies by the "
                "base. [[left]]Each step left divides.", 0.45, "body"),
    ]),
    ("CH2", "count the zeros, then the Moon in your head", [
        ("d1", "[[easy]]Base ten makes this almost too easy.", 0.80, "body"),
        ("d2", "[[tens]]Ten, a hundred, a thousand, ten thousand. [[logs1234]]Their logs: one, two, three, four. "
               "[[zeros]]The log counts the zeros.", 0.35, "body"),
        ("d3", "Every other number lands in between. [[five000]]Five thousand: between three and four. "
               "[[tendigit]]A ten-digit number: between nine and ten.", 0.40, "body"),
        ("d4", "[[digits]]The whole-number part is always the number of digits, minus one.", 0.40, "body"),
        ("d5", "That turns the log into [[page]]a ruler for things that do not fit on one page.", 0.45, "body"),
        ("d6", "[[linear]]Put the Moon and this sheet on an ordinary scale, and [[vanish]]the sheet vanishes.", 0.40, "body"),
        ("d7", "[[logscale]]On a log scale, each tick is ten times the last. [[ticks]]Sheet to Moon: twelve and a "
               "half ticks.", 0.40, "body"),
        ("d8", "Now the Moon, [[inhead]]in your head. [[tenfolds]]Ten folds give a thousand and twenty-four. "
               "[[callit]]Call it a thousand.", 0.60, "body"),
        ("d9", "[[threezeros]]So every ten folds adds three zeros.", 0.35, "body"),
        ("d10", "[[moonmath]]Twelve and a half zeros, times ten over three: [[fortytwo]]about forty-two folds.", 0.40, "body"),
        ("d11", "That is [[cob]]a change of base: the same distance, counted in folds instead of zeros. "
                "[[x33]]Multiply by about three point three.", 0.45, "body"),
    ]),
    ("CH3", "multiplying by adding: Napier and the slide rule", [
        ("m1", "Logarithms have one superpower: they turn [[times]]multiplying into [[plus]]adding.", 0.90, "body"),
        ("m2", "[[f3b]]Three folds: eight layers. [[f2b]]Two more folds: times four.", 0.40, "body"),
        ("m3", "[[l32]]Thirty-two layers, from [[five]]five folds. [[threeplustwo]]Three plus two.", 0.35, "body"),
        ("m4", "The layers multiplied. [[foldsadd]]The folds just added. [[rule]]The log of a product is the sum "
               "of the logs.", 0.40, "body"),
        ("m5", "[[unfold]]Unfold, and dividing becomes subtracting.", 0.40, "body"),
        ("m6", "[[y1614]]In sixteen fourteen, John Napier published this idea, after some twenty years of work.", 0.70, "body"),
        ("m7", "[[hand]]Astronomers and navigators spent days multiplying long numbers by hand. "
               "[[slip]]One slip could ruin weeks of work.", 0.35, "body"),
        ("m8", "With [[tables]]a book of logarithms, you look up two numbers, [[addlogs]]add them, and look up the "
               "answer. [[dayminute]]A day of multiplying became a minute of adding.", 0.40, "body"),
        ("m9", "[[y1622]]In sixteen twenty-two, William Oughtred put two log rulers side by side.", 0.45, "body"),
        ("m10", "[[slide]]Slide one along the other, and adding lengths multiplies numbers. [[twothree]]Two times "
                "three: slide, read, [[six]]six.", 0.35, "body"),
        ("m11", "[[pocket]]The slide rule rode in engineers' pockets for three centuries. [[apollo]]It even flew "
                "on Apollo.", 0.40, "body"),
    ]),
    ("CH4", "scales that count: quakes, sound, acid, senses", [
        ("s1", "Whenever something runs from tiny to gigantic, we measure it by [[steps]]counting steps of ten.", 0.90, "body"),
        ("s2", "[[quake2]]Earthquakes. Each step up in magnitude means [[amp10]]ten times the swing on a seismograph, "
               "[[e32]]and about thirty-two times the energy.", 0.40, "body"),
        ("s3", "So [[m7]]a magnitude seven is not a bit stronger than a six. [[x32]]It is thirty-two times the "
               "energy, [[x1000]]and a thousand times a five.", 0.40, "body"),
        ("s4", "[[sound]]Sound. The quietest sound you can hear and the loudest you can bear differ in power by "
               "[[trillion]]a factor of a trillion.", 0.60, "body"),
        ("s5", "[[db]]Decibels count the tens. Every ten decibels is ten times the power, so [[db120]]a trillion "
               "fits into a hundred and twenty.", 0.40, "body"),
        ("s6", "[[ph]]Acidity. [[lemon]]Lemon juice sits near pH two, [[water]]pure water at seven. [[ph5]]Five "
               "steps apart: a hundred thousand times more hydrogen ions.", 0.60, "body"),
        ("s7", "And your own senses [[senses]]count the same way.", 0.60, "body"),
        ("s8", "[[candle1]]One candle in a dark room, then [[candle2]]a second: the light doubles, and you notice "
               "instantly. [[candles100]]Add one to a hundred candles, and [[nothing]]nothing seems to change.", 0.35, "body"),
        ("s9", "[[ratio]]You notice ratios, not differences.", 0.40, "body"),
        ("s10", "[[piano]]Your ears do it with pitch. [[octave]]Each octave doubles the frequency, yet every octave "
                "sounds like [[samestep]]the same step.", 0.40, "body"),
    ]),
    ("CH5", "the natural log, e, and the rule of seventy-two", [
        ("n1", "One logarithm gets a special name, and a strange base: [[e]]two point seven one eight. "
               "[[enum]]The number e.", 0.90, "body"),
        ("n2", "It comes from money. [[dollar]]Put one dollar in a bank that pays a hundred percent a year.", 0.40, "body"),
        ("n3", "[[yearly]]Paid once, at the end of the year: two dollars.", 0.35, "body"),
        ("n4", "[[halves]]Paid twice, fifty percent each half: two twenty-five.", 0.30, "body"),
        ("n5", "[[monthly]]Monthly: two sixty-one. [[daily]]Daily: two seventy-one.", 0.30, "body"),
        ("n6", "[[instant]]Pay every instant, and it does not explode. It settles at [[elimit]]two point seven one "
               "eight. [[eagain]]e.", 0.40, "body"),
        ("n7", "So e is what [[e100]]a hundred percent growth gives you, when it never stops compounding.", 0.40, "body"),
        ("n8", "[[ln]]The natural log runs that backwards: how long must you grow to reach a target?", 0.45, "body"),
        ("n9", "[[double]]To double: [[ln2]]zero point six nine three.", 0.35, "body"),
        ("n10", "[[rate]]Grow at r percent instead, and you wait a hundred over r times longer: [[n693]]sixty-nine "
                "point three, over r.", 0.40, "body"),
        ("n11", "[[r72]]Bankers round it to seventy-two. It divides nicely, and [[near8]]it is almost exact near "
                "eight percent: [[rule72]]the rule of seventy-two.", 0.40, "body"),
        ("n12", "[[nine]]Nine percent a year: seventy-two over nine. [[eightyears]]Your money doubles in about "
                "eight years.", 0.40, "body"),
        ("n13", "[[bacteria]]Bacteria dividing, [[carbon]]radioactive carbon fading, [[loan]]a loan growing: "
                "whenever change is proportional to what is already there, [[ecount]]e and its logarithm do the "
                "counting.", 0.45, "body"),
    ]),
    ("END", "bookend and the next question", [
        ("z1", "[[backsheet]]Back to that sheet of paper.", 0.90, "body"),
        ("z2", "[[jumps]]Each fold doubled the stack, in jumps. Now imagine growth with no jumps at all: "
               "[[instantly]]growing every instant, by exactly its own size.", 0.45, "body"),
        ("z3", "[[onecurve]]Only one curve grows like that: [[slope]]its slope always equals its height. "
               "[[ex]]That is e to the x, and [[next]]it is next.", 0.45, "body"),
    ]),
]
