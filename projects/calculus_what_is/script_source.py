"""Narration for "What Is Calculus, Really?" (working title), written for the owner to record in their own voice.

Original script. It learns from Median's "Giải tích là gì?" (research/REFERENCE-STUDY.md) but uses none of its
objects, numbers or sequences. Spine: one suburban train, two dashboard dials, two questions that look impossible.
  speedometer -> derivative (zoom until the curve is a line)
  odometer    -> integral   (add thinner and thinner strips)
  one dial    -> fundamental theorem (the lantern "now" line)
Gates: LONGFORM_RULES.md layered 8-12 min template; 30-second test; hook_lint.py; tools/verify_math.py checks every
number. [[tag]] marks the spoken word that triggers a visual (see design/SHOT-LIST.md).

Fields: (id, text, pause_before_seconds, kind)
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "two dials, two impossible questions", [
        ("h1", "A train's [[speedo]]speedometer claims something [[impossible]]impossible: your speed at one single "
               "instant.", 0.0, "hook"),
        ("h2", "[[freeze]]Freeze that instant, and you hit the question that [[calculus]]started calculus.", 0.5, "hook"),
        ("h3", "In a frozen instant, the train covers [[nodist]]no distance in [[notime]]no time. And speed is "
               "[[dist]]distance over time.", 0.4, "hook"),
        ("h4", "[[zz]]Nothing over nothing. Your [[calc]]calculator calls that an error. The [[needle]]needle says "
               "seventy-two.", 0.35, "hook"),
        ("h5", "So [[why]]why does it get a number at all?", 0.4, "hook"),
        ("h6", "And the [[odo]]odometer adds up kilometres, though the speed [[wobble]]never holds still. What is it "
               "[[adding]]adding?", 0.5, "hook"),
        ("h7", "Both dials run on [[one]]one idea: calculus. [[byend]]By the end, you'll see where the [[p1]]seventy-two "
               "comes from, how the odometer [[p2]]adds up a speed that never stops changing, and why both dials are "
               "[[p3]]secretly one dial.", 0.5, "promise"),
    ]),
    ("STRANGE", "older than trains: Zeno's arrow, Newton and Leibniz", [
        ("z1", "This [[older]]frozen instant is older than trains.", 0.9, "story"),
        ("z2", "Nearly two and a half thousand years ago, the Greek thinker [[zeno]]Zeno froze an arrow in flight. "
               "At any single instant, he said, the arrow just [[sits]]sits in one place. It isn't moving. And time "
               "is made of instants. So [[when]]when does the arrow ever move?", 0.4, "story"),
        ("z3", "For two thousand years, nobody could turn that into [[maths]]mathematics.", 0.5, "story"),
        ("z4", "Then [[newton]]Isaac Newton in England, and a few years later [[leibniz]]Gottfried Leibniz in Paris, "
               "found the same answer independently, and spent years [[argue]]arguing about who found it first.",
         0.4, "story"),
        ("z5", "Their answer starts with a trick. [[never]]Never stand on the instant. [[walkup]]Walk up to it.", 0.5,
         "story"),
    ]),
    ("ZOOM", "the speedometer: derivative as a zoom", [
        ("d1", "Here's the [[graph]]journey as a picture: [[taxis]]time along the bottom, [[saxis]]distance from the "
               "platform going up.", 0.9, "build"),
        ("d2", "The train speeds up steadily, so the curve [[bends]]bends upward. This one is distance equals "
               "[[quarter]]a quarter of t squared.", 0.4, "build"),
        ("d3", "The instant we froze was [[at40]]forty seconds after leaving, with the needle on seventy-two. By then "
               "the train is [[m400]]four hundred metres out.", 0.4, "build"),
        ("d4", "We can't measure speed at the instant. But we can measure it over [[w1]]one second. From forty to "
               "forty-one seconds, the train covers [[r1]]twenty point two five metres: twenty point two five metres "
               "per second.", 0.5, "build"),
        ("d5", "Shrink the window to [[w01]]a tenth of a second: [[r01]]twenty point zero two five.", 0.4, "build"),
        ("d6", "[[w001]]A hundredth of a second: [[r001]]twenty point zero zero two five.", 0.4, "build"),
        ("d7", "What will [[w0001]]a thousandth of a second give?", 0.5, "check"),
        ("d8", "[[r0001]]Twenty point zero zero zero two five.", 1.0, "check"),
        ("d9", "Every window is a real division. [[nozero]]No zeros anywhere. And the answers are closing in on "
               "[[twenty]]one number: twenty metres per second.", 0.5, "build"),
        ("d10", "Twenty metres per second, [[x36]]times three point six, is [[k72]]seventy-two kilometres an hour. "
                "That's the needle.", 0.4, "payoff"),
        ("d11", "Here's the part textbooks [[rush]]rush past. We never divided by zero. We asked where the honest "
                "divisions are [[heading]]heading. That destination has a name: a [[limit]]limit.", 0.7, "payoff"),
        ("d12", "Now watch the picture while the window shrinks. The line through [[secant]]two points swings round "
                "and settles into the one line that just [[touch]]touches the curve at forty seconds.", 0.6, "build"),
        ("d13", "[[zoomin]]Zoom in on that point, and the curve straightens out until you [[cant]]can't tell it from "
                "the line.", 0.4, "build"),
        ("d14", "Its [[steep]]steepness is the speed at that instant. That steepness is called the "
                "[[derivative]]derivative.", 0.5, "payoff"),
        ("d15", "You can do every window at once. Over [[anyh]]any window h, the average speed works out to "
                "[[t20h]]twenty, plus h over four. Shrink h, and the extra part [[melts]]melts away.", 0.6, "build"),
        ("d16", "Do it for [[anyt]]any time t, and you get speed equals [[half]]t over two.", 0.4, "build"),
        ("d17", "And the rule you memorised, that the derivative of [[rule]]t squared is two t? It's this zoom, done "
                "once, [[every]]for every point at the same time.", 0.5, "payoff"),
    ]),
    ("ODOMETER", "the odometer: integral as thinner and thinner strips", [
        ("i1", "Now [[turn]]turn the question around. Suppose all you have is the speedometer. Can you work out "
               "[[howfar]]how far the train went?", 1.0, "build"),
        ("i2", "If the speed stayed fixed, it's one multiplication. On a speed graph, that's a [[rect]]rectangle, and "
               "its area is the distance.", 0.5, "build"),
        ("i3", "But our train's speed [[climbs]]climbs the whole time: a straight line, up to twenty metres per second "
               "at forty seconds.", 0.4, "build"),
        ("i4", "So cut the forty seconds into [[four]]four strips, and pretend the speed is frozen inside each one. "
               "Use the speed at the start of each strip, and you get [[u300]]three hundred metres. Too little.", 0.5,
         "build"),
        ("i5", "Use the speed at the end of each strip: [[o500]]five hundred. Too much.", 0.4, "build"),
        ("i6", "The truth is [[trapped]]trapped between them. Cut thinner. [[ten]]Ten strips: three hundred and sixty, "
               "and four hundred and forty.", 0.5, "build"),
        ("i7", "[[hundred]]A hundred strips: three hundred and ninety-six, and four hundred and four.", 0.4, "check"),
        ("i8", "The gap closes on [[f400]]one number. Four hundred metres.", 0.8, "payoff"),
        ("i9", "And four hundred is exactly where the [[agree]]distance curve put the train at forty seconds. The "
               "strips agree with the odometer.", 0.5, "payoff"),
        ("i10", "Adding thinner and thinner strips is the second half of calculus: the [[integral]]integral. Leibniz "
                "wrote it as a [[tallS]]tall, stretched S, for sum.", 0.6, "payoff"),
        ("i11", "For a straight speed line, a [[triangle]]triangle would have done. Calculus earns its keep when there's "
                "[[notri]]no triangle at all.", 0.7, "build"),
        ("i12", "Here's the [[run]]whole run to the next station: speed up, cruise, brake. And real speed "
                "[[wob]]wobbles all the way.", 0.5, "build"),
        ("i13", "No shape from geometry fits that. The [[strips2]]strips still do. Thinner and thinner, and the total "
                "settles on [[km2]]two kilometres: the distance between the stations.", 0.5, "payoff"),
    ]),
    ("ONEDIAL", "one dashboard: the fundamental theorem", [
        ("f1", "So one dial is a [[slope]]slope, and the other is an [[area]]area. Here's the surprise: they're "
               "[[same]]the same dial, read two ways.", 1.0, "build"),
        ("f2", "Stack the two graphs: [[top]]distance above, [[bottom]]speed below, sharing [[clock]]one clock.", 0.5,
         "build"),
        ("f3", "Carry a [[lantern]]lantern along the clock. The lantern is now.", 0.5, "build"),
        ("f4", "Below, the [[behind]]area behind the lantern is everything the train has covered so far. That's the "
               "odometer reading: the [[height]]height of the distance curve above.", 0.5, "build"),
        ("f5", "Now [[step]]step the lantern forward, just a little. The area grows by one [[sliver]]thin sliver. Its "
               "height is the speed right now. Its width is the tiny step.", 0.5, "build"),
        ("f6", "So the odometer [[turns]]turns at exactly the rate the speedometer shows. The [[slopetop]]slope of the "
               "top graph is the height of the bottom one.", 0.6, "payoff"),
        ("f7", "Slope of the distance is the speed. [[areabot]]Area under the speed is the distance. Differentiation "
               "and integration [[undo]]undo each other.", 0.6, "payoff"),
        ("f8", "That's the [[ftc]]fundamental theorem of calculus. Your textbook gives it [[two]]two chapters. On a "
               "train, it's [[dash]]one dashboard.", 0.6, "payoff"),
        ("f9", "It also hands you a [[shortcut]]shortcut. To add up the speed t over two from zero to forty seconds, "
               "you don't need a single strip. Ask which distance has t over two as its slope. [[qt2]]A quarter t "
               "squared. At forty: [[f400b]]four hundred. Done.", 0.6, "payoff"),
    ]),
    ("OBJECTION", "the viewer's objection, and the honest footnote", [
        ("o1", "Now, a fair [[objection]]objection. A real speedometer doesn't take a limit. It counts [[pulses]]wheel "
               "turns over a short window, a fraction of a second, and divides. That's an average!", 1.0, "objection"),
        ("o2", "You're right, and that's the [[footnote]]honest footnote. One reason a needle can trail a little behind "
               "a hard brake is that it's always reporting the last window.", 0.5, "footnote"),
        ("o3", "Calculus is why that average is worth trusting. It says exactly what the averages approach, and how "
               "far off any window can be. For our train, a window of h seconds is off by [[err]]h over four metres "
               "per second. A tenth of a second is off by just [[cm]]two and a half centimetres per second.", 0.5,
         "footnote"),
    ]),
    ("CLOSE", "back to the frozen instant", [
        ("c1", "So, back to the [[back]]frozen instant. At that instant, the train really does move zero metres in "
               "zero seconds. Seventy-two isn't a division at all. It's where [[every2]]every honest division is "
               "heading.", 1.0, "close"),
        ("c2", "I used to think calculus was [[twoch]]two chapters of formulas. It's one idea, asked in two directions. "
               "How fast is it [[now]]changing right now? And how much has it [[sofar]]added up so far?", 0.7,
         "close"),
        ("c3", "Next time: if speed is the slope of distance, what's the [[next]]slope of speed, and why does your "
               "stomach feel it when the train brakes?", 0.6, "close"),
        ("c4", "Tell me in the comments: when the train [[stop]]brakes to a stop at the next station, what does the "
               "speedometer read, and what is the odometer doing at that moment?", 0.5, "close"),
        ("c5", "[[signoff]]Neutron and Numbers. Making the complex, simple.", 0.8, "signoff"),
    ]),
]
