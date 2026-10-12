"""Narration of the Newton film as RECORDED by the user (audio/narration_upload_1.mp3, 7:22, voice + soft music bed).

The user wrote and recorded this shorter script themselves. No text file came with the audio, so the transcript
below was reconstructed from the recording: offline pocketsphinx recognition, then constrained decoding (JSGF
alternatives) on unclear phrases. Uncertain function words are listed in audio/TRANSCRIPT-NOTES.md. Every sentence
has a stable id. [[tag]] precedes the spoken word that triggers a visual. tools/align_anchor.py measures every word,
so the film locks to the voice. (The earlier 22-minute draft is kept in script_long_draft.py; it was not recorded.)

Fields: (id, text, pause_before_seconds, kind)
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "the Moon question and two balls", [
        ("h1", "[[gravity]]Gravity pulls [[moon]]the Moon toward Earth [[every]]every second. [[why]]So why doesn't it "
               "hit us?", 0.00, "hook"),
        ("h2", "[[smaller]]Let's start smaller. [[balls]]Two balls, [[ab]]A and B, at the edge of [[table]]a table.", 0.80, "hook"),
        ("h3", "[[dropa]]Ball A is dropped. [[flickb]]Ball B is flicked off sideways, fast. [[which]]Which hits the "
               "floor first?", 0.55, "hook"),
        ("h4", "[[further]]B has much further to travel, but [[straight]]A just falls straight down. [[awins]]A should "
               "win.", 0.30, "hook"),
        ("h5", "[[slowmo]]Here they are, slowed down ten times.", 0.30, "hook"),
        ("h6", "[[together]]They land together. [[everytime]]Every time.", 0.70, "hook"),
        ("h7", "[[flick10]]Flick B ten times faster, and [[still]]they still land together.", 0.55, "hook"),
        ("h8", "[[fact]]And that one fact is [[answer]]the whole answer to the Moon.", 0.60, "hook"),
        ("h9", "[[byend]]By the end, you'll use it to work out [[howfar]]how far the Moon falls in one second.", 0.45, "hook"),
        ("h10", "[[thismuch]]About this much.", 0.60, "hook"),
        ("h11", "[[no]]No. [[mm]]One point four millimetres. [[doneit]]It's done that every second for "
                "[[billion]]four and a half billion years, and [[misses]]it still misses.", 0.35, "hook"),
    ]),
    ("STROBE", "freeze-frames: two motions at once", [
        ("s1", "[[freeze]]Freeze both balls with [[flash]]a flash of light, [[tenps]]ten times every second.", 0.70, "body"),
        ("s2", "[[starta]]Start with ball A.", 0.50, "body"),
        ("s3", "[[first]]After the first flash, it's about [[cm5]]five centimetres down. [[cm20]]Then twenty, "
               "[[cm45]]then forty-five, [[cm80]]then eighty.", 0.35, "body"),
        ("s4", "[[nowb]]Now ball B.", 0.20, "body"),
        ("s5", "[[ffl]]Flash for flash, it is at [[sameh]]exactly the same height.", 0.35, "body"),
        ("s6", "[[sideways]]Sideways, B moves the same [[cm20s]]twenty centimetres every flash.", 0.35, "body"),
        ("s7", "[[never1]]It never speeds up, and [[never2]]it never slows down.", 0.25, "body"),
        ("s8", "[[twothings]]So B is doing two things at once: [[fallinga]]falling exactly like A, and "
               "[[sliding]]sliding sideways at a steady speed.", 0.30, "body"),
        ("s9", "[[nopush]]Nothing pushes it sideways, so [[cantchange]]its sideways speed can't change.", 0.55, "body"),
        ("s10", "[[law1]]That's Newton's first law: [[noforce]]no force, no change in motion.", 0.25, "body"),
        ("s11", "[[notcare]]And the fall doesn't care about the sliding.", 0.55, "body"),
        ("s12", "[[decides]]The sideways speed decides [[where]]where it lands, [[notwhen]]not when.", 0.25, "body"),
        ("s13", "[[numbers]]Try it with numbers. [[kick]]Kick a ball straight off [[wall]]a five-metre wall at "
                "[[eight]]eight metres per second.", 0.40, "body"),
        ("s14", "[[fall5]]Falling five metres takes [[onesec]]about one second, [[kicked]]kicked or not.", 0.55, "body"),
        ("s15", "[[out8]]In that second, the ball travels eight metres out.", 0.30, "body"),
        ("s16", "[[onecurve]]One curved path: [[twomotions]]two simple motions, stacked on top of each other.", 0.50, "body"),
        ("s17", "[[weigh]]But those two balls weigh the same.", 0.20, "body"),
    ]),
    ("WEIGHT", "heavy and light fall together", [
        ("m1", "[[heavierb]]What if B is much heavier?", 0.35, "body"),
        ("m2", "[[surely]]Surely a heavier ball falls faster.", 0.30, "body"),
        ("m3", "[[book]]Drop a heavy book [[sheet]]and a sheet of paper.", 0.45, "body"),
        ("m4", "[[slams]]The book slams down. [[drifts]]The paper drifts.", 0.30, "body"),
        ("m5", "Now [[ontop]]lay the sheet flat on top of the book, and [[dropagain]]drop them again.", 0.60, "body"),
        ("m6", "[[landtog]]They land together. [[notheavier]]The paper didn't get any heavier.", 0.40, "body"),
        ("m7", "[[pushedair]]The book simply pushed the air out of its way.", 0.35, "body"),
        ("m8", "[[noair]]Take the air away completely, and [[bowling]]a bowling ball and [[feather]]a feather hit the "
               "floor at [[instant]]the same instant.", 0.60, "body"),
        ("m9", "[[filmed]]It's been filmed, in [[chamber]]the world's largest vacuum chamber. [[heres]]Here's why.", 0.30, "body"),
        ("m10", "[[pull2]]Gravity pulls a ball that's twice as heavy [[twicehard]]twice as hard.", 0.40, "body"),
        ("m11", "[[butball]]But a ball that's twice as heavy is also [[twicemove]]twice as hard to get moving.", 0.30, "body"),
        ("m12", "[[law2]]That's Newton's second law.", 0.40, "body"),
        ("m13", "[[fma]]Force equals mass times acceleration.", 0.30, "body"),
        ("m14", "[[twicepull]]Twice the pull, divided by [[twicemass]]twice the mass:", 0.70, "body"),
        ("m15", "[[cancel]]the twos cancel. [[everything]]So everything falls the same way:", 0.45, "body"),
        ("m16", "[[ten]]about ten metres per second faster, every second. [[heavylight]]Heavy or light, "
                "[[thrown]]thrown or dropped.", 0.40, "body"),
    ]),
    ("ORBIT", "throw harder: the ground curves away", [
        ("o1", "[[goback]]So go back to ball B, and [[harder]]throw harder.", 0.30, "body"),
        ("o2", "[[faster]]Faster, and it lands [[further_o2]]further away. [[faster2]]Faster still: [[further2]]further "
               "again.", 0.55, "body"),
        ("o3", "[[flat]]On a flat floor, it would always land in the end.", 0.75, "body"),
        ("o4", "[[notflat]]But the Earth isn't flat. [[over8]]Over eight kilometres, [[curves]]the ground curves down "
               "by [[m5]]about five metres.", 0.30, "body"),
        ("o5", "[[firstsec]]And in its first second of falling, [[anything]]anything drops [[five]]about five "
               "metres.", 0.55, "body"),
        ("o6", "[[imagine]]So imagine throwing it sideways at [[kms8]]eight kilometres every second, "
               "[[noairway]]with no air in the way.", 0.70, "body"),
        ("o7", "[[onesec_o7]]In one second, it falls [[falls5]]five metres. [[samesec]]In that same second, "
               "[[groundaway]]the ground curves five metres away beneath it.", 0.50, "body"),
        ("o8", "[[falling]]It's falling the whole time.", 0.40, "body"),
        ("o9", "[[never]]It just never gets any closer to the ground. [[orbit]]That's an orbit: [[forever]]falling "
               "forever, [[missing]]always missing.", 0.30, "body"),
        ("o10", "[[nospeed]]And gravity doesn't speed it up.", 0.70, "body"),
        ("o11", "[[right]]It pulls at right angles to the motion, [[turns]]so it only turns it.", 0.35, "body"),
        ("o12", "[[above]]Above the air, [[iss]]the Space Station does exactly that. [[issspeed]]It moves at nearly "
                "eight kilometres every second.", 0.65, "body"),
        ("o13", "[[float]]Astronauts float.", 0.60, "body"),
        ("o14", "[[notbecause]]Not because there's no gravity up there. [[km400]]Four hundred kilometres up, "
                "[[ninety]]it's still about ninety percent as strong.", 0.35, "body"),
        ("o15", "[[falltog]]They float because the station and everyone in it are falling together.", 0.40, "body"),
        ("o16", "[[feet]]Nothing is pushing on their feet.", 0.35, "body"),
    ]),
    ("MOON", "the Moon test: 1.4 millimetres", [
        ("n1", "[[brings]]Which brings us to the Moon. [[km1]]It moves at only about one kilometre every second. "
               "[[fallin]]So why doesn't it fall in?", 0.55, "body"),
        ("n2", "[[farther]]Because it's much farther away.", 0.60, "body"),
        ("n3", "[[sixty]]About sixty times farther from Earth's centre than you are.", 0.30, "body"),
        ("n4", "[[guess]]Newton guessed that [[square]]gravity gets weaker with the square of the distance.", 0.60, "body"),
        ("n5", "[[sixtyx]]Sixty times farther: [[sixsix]]sixty times sixty, [[x3600]]three thousand six hundred times "
               "weaker.", 0.30, "body"),
        ("n6", "[[ground5]]Near the ground, a ball falls about five metres in its first second.", 0.30, "body"),
        ("n7", "[[divide]]Divide that by three thousand six hundred.", 0.45, "body"),
        ("n8", "[[sopull]]So in one second, gravity should pull the Moon [[mm14]]about one point four millimetres "
               "[[below]]below the straight line it would otherwise follow. [[prediction]]That's the prediction.", 0.60, "body"),
        ("n9", "[[check]]Now check it against the Moon's real path.", 0.65, "body"),
        ("n10", "[[moves1]]In one second, the Moon moves about one kilometre along its orbit.", 0.30, "body"),
        ("n11", "[[circle]]On a circle the size of that orbit, [[line1]]a straight line one kilometre long ends "
                "[[abovecurve]]about one point four millimetres above the curve.", 0.45, "body"),
        ("n12", "[[gravfall]]The fall that gravity predicts, and [[realcurve]]the curve the Moon really follows:", 0.50, "body"),
        ("n13", "[[same14]]the same one point four millimetres.", 0.60, "body"),
        ("n14", "[[notcloser]]And that doesn't mean the Moon gets closer.", 0.50, "body"),
        ("n15", "[[each]]Each second, it falls one point four millimetres below its straight line, and "
                "[[curvesaway]]its orbit curves away by the same amount.", 0.50, "body"),
        ("n16", "[[thepull]]The pull that drops the ball off the table, [[weaker]]three thousand six hundred times "
                "weaker, [[holds]]is exactly what holds the Moon on its path.", 0.40, "body"),
        ("n17", "[[footnote]]Now, an honest footnote: [[oval]]the real orbit is slightly oval, and [[drift]]the Moon "
                "drifts about four centimetres further away each year. [[neither]]Neither changes the one point four "
                "millimetres.", 0.75, "body"),
    ]),
    ("END", "an orbit is a fall that keeps missing", [
        ("e1", "[[chapter]]And are orbits a separate chapter from falling?", 0.70, "body"),
        ("e2", "[[arent]]They aren't. [[orbitfall]]An orbit is a fall that keeps missing.", 0.35, "body"),
        ("e3", "[[eball]]The ball off the table, [[estation]]the Space Station, [[emoon]]the Moon: [[samefall]]the same "
               "fall. [[onlyside]]Only the sideways speed is different.", 0.60, "body"),
        ("e4", "[[fallingnow]]The Moon is falling toward us right now. [[keeps]]It just keeps missing.", 0.70, "body"),
        ("e5", "[[distances]]And those fall distances, [[d5]]five, [[d20]]twenty, [[d45]]forty-five: [[grow]]they grow "
               "with the square of the time.", 0.40, "body"),
        ("e6", "[[whysq]]Why squared? [[area]]That's an area under a straight line, and [[calculus]]it's exactly "
               "where calculus begins.", 0.45, "body"),
    ]),
]
