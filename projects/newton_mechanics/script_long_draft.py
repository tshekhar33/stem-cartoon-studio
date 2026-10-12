"""DRAFT (not recorded): the original 22-minute script written before the user supplied their own shorter narration.

Original English script. It keeps the user-requested shape of the reference (a two-part hook, then kinematics ->
frames -> Newton's three laws -> everyday forces -> a payoff that answers the hook), but every example, number,
staging and sentence is our own (see DIFFERENCE-AUDIT.md). Every sentence has a stable id. Inline markers
[[tag]] precede the spoken word that triggers a visual. tools/build_script.py turns this into script.md and
audio/timing.planned.json; after recording, tools/align_anchor.py measures every word and the film re-locks to
the voice. Numbers are written as spoken. Values are checked by tools/verify_math.py.

Fields: (id, text, pause_before_seconds, kind)   kind: 'hook' brisk | 'body' normal
"""

TAIL_END_SCREEN = 12.0

ACTS = [
    ("HOOK", "a book, a sheet, and a falling Moon", [
        ("h1", "[[book]]A heavy book. [[sheet]]A single sheet of paper. [[drop]]Drop them together.", 0.30, "hook"),
        ("h2", "[[thud]]The book slams down. [[flutter]]The paper drifts, and takes its time.", 0.35, "hook"),
        ("h3", "[[heavier]]Heavier things fall faster. That feels obvious.", 0.30, "hook"),
        ("h4", "Now [[ontop]]lay the sheet flat on top of the book, and [[drop2]]drop them again.", 0.40, "hook"),
        ("h5", "[[together]]They land together. The paper did not get any heavier. [[what]]So what changed?", 0.80, "hook"),
        ("h6", "[[moon]]Here is a stranger one. [[falling]]The Moon is falling. Right now. Toward us.", 0.90, "hook"),
        ("h7", "[[mm]]About one point four millimetres every second. [[billion]]It has been falling for four and a half "
               "billion years, [[never]]and it has never landed.", 0.35, "hook"),
        ("h8", "[[same]]The paper and the Moon are the same puzzle, and [[newton]]one set of ideas solves both.", 0.60, "hook"),
        ("h9", "[[promise]]By the end of this video, you will work out that one point four millimetres yourself, "
               "[[tools]]with nothing but a few rules about motion.", 0.35, "hook"),
        ("h10", "[[start]]But first, a simpler question: [[where]]where is something?", 0.50, "hook"),
    ]),
    ("P1", "where is it? position, distance, displacement", [
        ("w1", "[[origin]]To say where something is, you need a starting mark. In physics, it is called the "
               "origin.", 1.00, "body"),
        ("w2", "[[line]]Lay a number line along a street. [[door]]Pip's front door is zero. [[stop]]The bus stop is "
               "eighty metres to the right.", 0.40, "body"),
        ("w3", "[[walk]]Pip walks to the stop, [[keys]]remembers the keys are still at home, [[back]]walks back, "
               "[[again]]and walks to the stop again.", 0.40, "body"),
        ("w4", "How far did Pip go? [[watch]]Pip's watch logs two hundred and forty metres. [[distance]]That is the "
               "distance: every metre walked, in any direction, added up.", 0.50, "body"),
        ("w5", "But Pip ended up [[disp]]just eighty metres from where the trip began. [[displacement]]That is the "
               "displacement: only the start and the finish count.", 0.40, "body"),
        ("w6", "[[nodir]]Distance has no direction. Like a car's odometer, it only ever goes up.", 0.45, "body"),
        ("w7", "[[dir]]Displacement has a direction. [[sign]]Along a line we use the sign: [[right]]to the right is "
               "plus, [[left]]to the left is minus.", 0.35, "body"),
        ("w8", "[[home]]Walk from the stop back home, and your displacement is [[minus80]]minus eighty metres.", 0.35, "body"),
        ("w9", "[[lap]]Run one full lap of a four-hundred-metre track: [[lapdist]]four hundred metres of distance, "
               "[[zero]]zero displacement.", 0.45, "body"),
        ("w10", "[[vector]]A quantity with a size and a direction is called a vector. [[arrow]]Draw it as an arrow: "
                "the length is the size, the head is the direction.", 0.45, "body"),
        ("w11", "[[vectors]]Most of mechanics is built from vectors, so it pays to keep asking: [[which]]which "
                "way?", 0.40, "body"),
    ]),
    ("P2", "how fast? speed and velocity", [
        ("v1", "[[howfast]]Next: how fast does position change?", 1.00, "body"),
        ("v2", "[[trip]]A road trip: three hundred kilometres in four hours. [[avg]]Average speed is distance over "
               "time: seventy-five kilometres an hour.", 0.40, "body"),
        ("v3", "[[gauge]]But the speedometer almost never said seventy-five. [[toll]]Zero at the toll booth, "
               "[[motorway]]a hundred and ten on the motorway.", 0.40, "body"),
        ("v4", "[[instant]]That needle shows instantaneous speed: the average over a moment so short that nothing "
               "has time to change.", 0.40, "body"),
        ("v5", "[[velocity]]Physics also separates speed from velocity. [[speedonly]]Speed is just how fast. "
               "[[veldir]]Velocity is how fast, and which way. It is a vector.", 0.45, "body"),
        ("v6", "[[avgvel]]So average velocity uses displacement, not distance.", 0.35, "body"),
        ("v7", "[[pipagain]]Pip's key trip took four minutes. [[pipspeed]]Two hundred and forty metres in four "
               "minutes is an average speed of one metre per second. [[pipvel]]But the average velocity is only a "
               "third of a metre per second, toward the bus stop.", 0.40, "body"),
        ("v8", "[[carousel]]Now picture a carousel horse, turning at a steady speed. [[samespeed]]Its speed never "
               "changes. [[changing]]Its velocity changes every instant, because its direction does.", 0.50, "body"),
        ("v9", "[[remember]]Keep that horse in mind. It comes back.", 0.35, "body"),
        ("v10", "[[uniform]]When velocity stays fixed, same speed and same direction, [[graph]]a graph of position "
                "against time is [[straight]]a straight line.", 0.45, "body"),
        ("v11", "[[rare]]Real things rarely do that for long. [[speedup]]They speed up, [[slowdown]]slow down, "
                "[[turn]]and turn. To describe that, we need one more quantity.", 0.40, "body"),
    ]),
    ("P3", "speeding up: acceleration", [
        ("a1", "[[accel]]Acceleration is how fast velocity changes.", 1.00, "body"),
        ("a2", "[[bus]]You can feel it. Stand on a bus as it pulls away, [[lurch]]and you lurch backward.", 0.40, "body"),
        ("a3", "[[cruise]]Once it cruises at a steady speed, you can stand without holding on. [[brake]]When it "
               "brakes, you lurch forward.", 0.35, "body"),
        ("a4", "[[feel]]Your body does not feel velocity at all. Only changes in velocity.", 0.40, "body"),
        ("a5", "[[earth]]Right now, Earth is carrying you around the Sun at about thirty kilometres every second. "
               "[[nothing]]You feel nothing.", 0.45, "body"),
        ("a6", "[[units]]Acceleration is measured in metres per second, per second.", 0.50, "body"),
        ("a7", "[[bike]]A cyclist pulling away at one and a half metres per second squared [[t1]]is doing one and a "
               "half metres per second after one second, [[t2]]three after two seconds, [[t4]]six after four.", 0.35, "body"),
        ("a8", "[[formula]]Final velocity equals starting velocity, plus acceleration times time.", 0.40, "body"),
        ("a9", "[[avec]]Acceleration is a vector too. [[along]]Speeding up, it points along the motion. "
               "[[against]]Braking, it points against it. [[inward]]Turning at a steady speed, it points into the "
               "turn.", 0.45, "body"),
        ("a10", "[[area]]One more trick. Plot velocity against time, and [[under]]the area under the line is the "
                "displacement.", 0.50, "body"),
        ("a11", "[[six]]Let the cyclist accelerate for six seconds. [[nine]]Top speed: nine metres per second. "
                "[[tri]]The area is a triangle, half of six times nine: [[m27]]twenty-seven metres.", 0.35, "body"),
        ("a12", "[[nature]]Nature runs one constant-acceleration experiment everywhere, all the time. [[letgo]]Let "
                "go of anything, and watch.", 0.50, "body"),
    ]),
    ("P4", "letting go: free fall", [
        ("f1", "[[g]]Near the ground, with air out of the way, everything falls with the same acceleration: "
               "[[g98]]nine point eight metres per second squared. [[gname]]We call it g.", 1.00, "body"),
        ("f2", "[[ten]]Round it to ten for quick sums: [[each]]every second of falling adds about ten metres per "
               "second.", 0.40, "body"),
        ("f3", "[[diver]]A diver steps off a ten-metre platform.", 0.45, "body"),
        ("f4", "[[half]]The distance fallen is half of g, times time squared. [[solve]]So ten metres takes "
               "[[t14]]about one point four seconds.", 0.35, "body"),
        ("f5", "[[splash]]The diver hits the water at g times that time: about fourteen metres per second. "
               "[[kmh]]Fifty kilometres an hour.", 0.40, "body"),
        ("f6", "[[everything]]Everything. That is the surprising word. [[hookback]]Back to the book and the "
               "sheet.", 0.60, "body"),
        ("f7", "[[air]]The flat sheet has to shove a lot of air out of the way. [[shield]]On top of the book, the "
               "book clears the air for it, [[fallsg]]and the sheet simply falls at g.", 0.40, "body"),
        ("f8", "[[vacuum]]Pump the air out completely, and [[bowling]]a bowling ball and a feather hit the floor at "
               "the same instant. [[done]]It has been done, in the largest vacuum chamber on Earth.", 0.45, "body"),
        ("f9", "[[why]]Why heavy things do not fall faster, Newton's second law will answer exactly. [[hold]]Hold on "
               "to that.", 0.45, "body"),
        ("f10", "[[toss]]One more falling fact. Toss a ball straight up at fifteen metres per second.", 0.60, "body"),
        ("f11", "[[rise]]It loses ten metres per second, every second. [[apex]]After about one and a half seconds it "
                "stops, [[top]]right at the top, [[down]]then falls back, gaining speed at the same rate.", 0.35, "body"),
        ("f12", "[[zerov]]At the very top, its velocity is zero. [[stillg]]Its acceleration is not. [[pulled]]It is "
                "still being pulled down at g, even in the instant it hangs still.", 0.40, "body"),
        ("f13", "[[updown]]Straight up and down is one direction. [[angle]]Throw at an angle, and the path bends into "
                "a curve.", 0.45, "body"),
    ]),
    ("P5", "thrown: projectiles", [
        ("p1", "[[curve]]That curve is a parabola, and there is a neat way to tame it: [[split]]split the motion in "
               "two.", 1.00, "body"),
        ("p2", "[[horiz]]Sideways, nothing pushes or pulls, so the horizontal velocity [[const]]stays constant. "
               "[[vert]]Up and down, it is ordinary falling.", 0.40, "body"),
        ("p3", "[[indep]]And the two never interfere.", 0.35, "body"),
        ("p4", "[[table]]Roll one ball off a table, [[dropb]]and drop another from the same height at the same "
               "instant. [[flash]]Freeze the motion with a flash, many times a second.", 0.45, "body"),
        ("p5", "[[spacing]]The rolling ball covers equal distances sideways between flashes. [[match]]Its height, "
               "flash by flash, matches the dropped ball exactly. [[land]]They hit the floor together.", 0.40, "body"),
        ("p6", "[[wall]]So: kick a ball straight off a five-metre wall at eight metres per second.", 0.50, "body"),
        ("p7", "[[fall1]]The fall is the same as a drop: five metres takes about one second. [[eight]]In that "
               "second, the ball travels eight metres out.", 0.40, "body"),
        ("p8", "[[easy]]One curved problem becomes two easy ones.", 0.35, "body"),
        ("p9", "[[downa]]For anything thrown, the acceleration points straight down. [[turning]]But there is a "
               "motion where the acceleration keeps turning: [[circle]]going round in a circle.", 0.50, "body"),
    ]),
    ("P6", "round and round: circular motion", [
        ("c1", "[[horse]]Back to the carousel horse. [[steady]]Steady speed, but a velocity that never stops "
               "turning.", 1.00, "body"),
        ("c2", "[[tangent]]At every moment, the velocity points along the edge of the circle: [[straightoff]]the "
               "direction it would go if nothing held it.", 0.40, "body"),
        ("c3", "[[swing]]Swing a ball on a string, [[let]]let go, [[flies]]and it does not fly outward. "
               "[[tangent2]]It flies off along that tangent line, straight ahead.", 0.45, "body"),
        ("c4", "[[centre]]A changing velocity means acceleration. [[centripetal]]This one points to the centre, so "
               "it is called centripetal acceleration.", 0.40, "body"),
        ("c5", "[[size]]Its size is speed squared, divided by the radius. [[double]]Go twice as fast: four times the "
               "acceleration. [[tight]]Tighten the circle, and it grows again.", 0.40, "body"),
        ("c6", "[[needforce]]Something has to supply it. [[orbit]]For a satellite, it is gravity. [[car]]For a car "
               "on a bend, it is the grip of the tyres. [[ice]]Hit ice, and the car carries straight on.", 0.45, "body"),
        ("c7", "[[role]]So centripetal force is not a new kind of force. It is a job, done by gravity, friction, a "
               "string, or a wall.", 0.40, "body"),
        ("c8", "[[washer]]Look inside a washing machine on its spin cycle.", 0.50, "body"),
        ("c9", "[[water]]Water escapes through the holes, [[nobody]]not because anything flings it out, "
               "[[keeps]]but because nothing holds it in. It keeps going straight, [[clothes]]while the drum wall "
               "pushes the clothes around the circle, inward.", 0.35, "body"),
        ("c10", "[[inside]]From inside the drum, it would feel like a force throwing you outward. [[outside]]From "
                "outside, there is only the wall, pushing in.", 0.45, "body"),
        ("c11", "[[twoviews]]Two viewpoints, two stories, one event. [[whichright]]So which one is right?", 0.40, "body"),
    ]),
    ("P7", "who is moving? frames of reference", [
        ("r1", "[[plane]]You are on a plane, cruising at nine hundred kilometres an hour. [[seatmate]]To you, the "
               "person in the next seat is perfectly still. [[ground]]To someone on the ground, they are doing nine "
               "hundred.", 1.00, "body"),
        ("r2", "[[aisle]]A flight attendant walks toward the front at four kilometres an hour. [[you4]]To you: four. "
               "[[ground904]]To the ground: nine hundred and four.", 0.40, "body"),
        ("r3", "[[both]]Both are true. Motion is always measured against something, [[frame]]and that something is "
               "called a frame of reference.", 0.45, "body"),
        ("r4", "[[deep]]Here is the deep part. In smooth, level flight, [[pour]]a drink pours straight into the cup, "
               "[[tossball]]a tossed ball drops back into your hand, [[noidea]]and no experiment inside the cabin can "
               "tell you that you are moving.", 0.45, "body"),
        ("r5", "[[inertial]]A frame moving at constant velocity is called an inertial frame, [[samelaws]]and the laws "
               "of physics are the same in every one of them.", 0.40, "body"),
        ("r6", "[[landing]]Now the plane touches down and brakes hard. [[bottle]]A bottle rolls forward down the "
               "aisle. Nobody pushed it.", 0.50, "body"),
        ("r7", "[[cabin]]From your seat, some mystery force shoved it. [[fromground]]From the ground, it is simple: "
               "the bottle just kept going, [[slowed]]and the plane slowed down underneath it.", 0.40, "body"),
        ("r8", "[[noninertial]]Frames that speed up, slow down or rotate are called non-inertial. "
               "[[fictitious]]Inside them, fictitious forces appear, like that shove on the bottle, or the outward "
               "pull in the spin drum.", 0.45, "body"),
        ("r9", "[[kept]]That bottle, simply keeping its velocity, is one of the biggest ideas in physics. "
               "[[firstlaw]]It is Newton's first law. [[why]]And it is where we stop describing motion, and start "
               "explaining it.", 0.45, "body"),
    ]),
    ("P8", "law one: keep going", [
        ("i1", "[[force]]A force is a push or a pull. [[door]]Opening a door, [[suitcase]]dragging a suitcase, "
               "[[gravity]]Earth pulling on everything.", 1.00, "body"),
        ("i2", "[[fvec]]Forces have a direction, so they are vectors. [[net]]When several act at once, what matters "
               "is their sum: the net force.", 0.40, "body"),
        ("i3", "[[belief]]Everyday experience says motion needs a force. [[stopping]]Stop pushing, and things "
               "stop.", 0.45, "body"),
        ("i4", "[[carpet]]Slide a hockey puck across carpet: it stops almost at once. [[wood]]On a wooden floor, it "
               "goes further. [[ice]]On ice, it crosses the whole rink.", 0.40, "body"),
        ("i5", "[[less]]Less friction, longer slide. [[none]]Take friction away completely, and it would never "
               "stop.", 0.40, "body"),
        ("i6", "[[voyager]]Voyager One has had no engine pushing it forward for more than forty years. [[coast]]It "
               "is still moving away from the Sun at about seventeen kilometres per second.", 0.45, "body"),
        ("i7", "[[law1]]Newton's first law: if the net force on an object is zero, [[rest]]it stays at rest, "
               "[[moving]]or keeps moving in a straight line at a constant speed.", 0.50, "body"),
        ("i8", "[[inertia]]That refusal to change is called inertia.", 0.35, "body"),
        ("i9", "[[cloth]]It is why a tablecloth can be whipped out from under the dishes: [[brief]]the pull is too "
               "brief to get them moving.", 0.45, "body"),
        ("i10", "[[flip]]The first law flips the question. [[natural]]Steady motion needs no explanation. "
                "[[change]]Changes in motion do. [[cause]]Force does not cause motion. It causes acceleration.", 0.45, "body"),
        ("i11", "[[howmuch]]But how much acceleration, for how much force?", 0.40, "body"),
    ]),
    ("P9", "law two: force equals mass times acceleration", [
        ("m1", "[[stubborn]]Some objects are more stubborn than others.", 1.00, "body"),
        ("m2", "[[sled]]Give a sled with one child on it a shove. [[three]]Now the same shove, with three children "
               "aboard: [[third]]it picks up speed a third as fast.", 0.40, "body"),
        ("m3", "[[mass]]Mass is the measure of that stubbornness: the amount of inertia.", 0.40, "body"),
        ("m4", "[[law2]]Newton's second law ties it together. [[fma]]Net force equals mass times acceleration: F "
               "equals m a.", 0.45, "body"),
        ("m5", "[[read]]Read it both ways. [[doublef]]Double the force on the same object: double the acceleration. "
               "[[doublem]]Same force, double the mass: half the acceleration.", 0.40, "body"),
        ("m6", "[[samedir]]And because both sides are vectors, [[points]]the acceleration always points the way the "
               "net force points.", 0.40, "body"),
        ("m7", "[[newton]]The unit of force is the newton: [[onen]]the force that gives one kilogram an acceleration "
               "of one metre per second squared.", 0.45, "body"),
        ("m8", "[[scooter]]An electric scooter and its rider: a hundred kilograms in all. [[motor]]The motor pushes "
               "with three hundred newtons. [[drag]]Air and rolling resistance push back with fifty.", 0.50, "body"),
        ("m9", "[[netf]]Net force: two hundred and fifty newtons. [[a25]]Divide by a hundred kilograms: two and a "
               "half metres per second squared. [[notmotor]]Not three. It is the net force that counts.", 0.40, "body"),
        ("m10", "[[mw]]Here is a pair people mix up: mass and weight.", 0.50, "body"),
        ("m11", "[[massdef]]Mass is how much inertia you have, in kilograms. [[same]]It is the same on Earth, on the "
                "Moon, or floating in space.", 0.35, "body"),
        ("m12", "[[weightdef]]Weight is the pull of gravity on you, in newtons: [[mg]]mass times g.", 0.35, "body"),
        ("m13", "[[astro]]An eighty-kilogram astronaut weighs about seven hundred and eighty-five newtons on Earth, "
                "[[moonw]]and about a hundred and thirty on the Moon. [[still80]]Still eighty kilograms.", 0.40, "body"),
        ("m14", "[[lift]]So on the Moon you could lift a fridge, [[toe]]but kicking one would hurt just as much. "
                "Same mass, same inertia.", 0.40, "body"),
        ("m15", "[[answer]]And now, the falling puzzle. [[twice]]Make an object twice as heavy, and gravity pulls "
                "twice as hard. [[twiceinertia]]But it also has twice the inertia: it is twice as hard to speed "
                "up.", 0.55, "body"),
        ("m16", "[[cancel]]The two effects cancel exactly. [[mgm]]Force, m g, divided by mass, m, leaves g. The same "
                "for every object.", 0.40, "body"),
        ("m17", "[[thats]]That is why the book and the sheet fall together, once the air is out of the way.", 0.40, "body"),
        ("m18", "[[missing]]One piece is missing. [[comesfrom]]Every force comes from another object. "
                "[[pushback]]And that object gets pushed too.", 0.50, "body"),
    ]),
    ("P10", "law three: push back", [
        ("x1", "[[law3]]Newton's third law: [[AonB]]when A pushes on B, [[BonA]]B pushes back on A, just as hard, in "
               "the opposite direction.", 1.00, "body"),
        ("x2", "[[pair]]Forces always come in pairs, and both act at the same instant.", 0.40, "body"),
        ("x3", "[[skate]]Pip and Nova stand face to face on skateboards. [[push]]Pip pushes Nova. [[bothmove]]Both "
               "of them roll away.", 0.45, "body"),
        ("x4", "[[equal]]Equal masses: equal speeds. [[heavier]]Put a heavier friend on one board, and that board "
               "rolls away slower. [[sameforce]]The same force on each, more mass, less acceleration.", 0.40, "body"),
        ("x5", "[[pool]]A swimmer pushes the pool wall backward, [[wallpush]]and the wall pushes the swimmer "
               "forward.", 0.45, "body"),
        ("x6", "[[balloon]]Let go of a blown-up balloon: [[air]]it shoves air out of the back, [[zooms]]and the air "
               "shoves it forward.", 0.40, "body"),
        ("x7", "[[rocket]]A rocket does the same in empty space. [[exhaust]]It needs nothing to push against, except "
               "its own exhaust.", 0.40, "body"),
        ("x8", "[[paradox]]Here is a classic puzzle. [[horse]]A horse pulls a cart. The cart pulls back on the horse "
               "just as hard. [[cancelq]]So the forces cancel, [[nogo]]and nothing should move?", 0.55, "body"),
        ("x9", "[[different]]No. The two forces act on different objects. [[oncart]]To know how the cart moves, add "
               "up only the forces on the cart: [[horsepull]]the horse's pull forward, [[friction]]friction "
               "backward.", 0.50, "body"),
        ("x10", "[[onhorse]]And the horse moves forward because the ground pushes its hooves forward, harder than "
                "the cart pulls it back.", 0.40, "body"),
        ("x11", "[[forces]]With three laws in hand, all that is left is to spot the forces at work in everyday "
                "life.", 0.50, "body"),
    ]),
    ("P11", "everyday forces: weight, normal force, friction", [
        ("n1", "[[standing]]Stand still on the floor. [[gravity]]Gravity pulls you down. [[nofall]]You do not "
               "accelerate, so something must push up just as hard.", 1.00, "body"),
        ("n2", "[[normal]]The floor pushes up. It is called the normal force, because it acts at right angles to the "
               "surface.", 0.40, "body"),
        ("n3", "[[adjusts]]The normal force is not fixed. It adjusts. [[scale]]A bathroom scale does not measure "
               "gravity. It measures how hard it pushes up on you.", 0.45, "body"),
        ("n4", "[[squat]]Try it: stand on a scale and drop quickly into a squat. [[dips]]The reading dips as you "
               "start to fall, [[spikes]]then jumps above your weight as your legs stop you.", 0.45, "body"),
        ("n5", "[[jump]]Jump off it, and while you are in the air, [[zero]]it reads zero.", 0.40, "body"),
        ("n6", "[[friction]]Then there is friction: the force that resists one surface sliding over another.", 0.55, "body"),
        ("n7", "[[toolbox]]Pip tries to slide a heavy toolbox. [[gentle]]A gentle push: nothing. [[harder]]Harder: "
               "still nothing.", 0.40, "body"),
        ("n8", "[[static]]That is static friction. It grows to match your push, [[limit]]up to a limit.", 0.40, "body"),
        ("n9", "[[breaks]]Pass the limit, and the box breaks free. [[easier]]Suddenly it is easier to keep it moving, "
               "[[kinetic]]because sliding friction is weaker than the strongest static friction.", 0.40, "body"),
        ("n10", "[[depends]]How strong is friction? [[rough]]It depends on how rough the surfaces are, "
                "[[pressed]]and how hard they are pressed together.", 0.45, "body"),
        ("n11", "[[mu]]The roughness is a number called the coefficient of friction. [[press]]The pressing is the "
                "normal force. [[fmu]]Sliding friction is the coefficient times the normal force.", 0.40, "body"),
        ("n12", "[[full]]That is why a full toolbox is harder to slide than an empty one: it presses down harder.", 0.40, "body"),
        ("n13", "[[abs]]And it is why cars have anti-lock brakes. [[rolling]]A rolling tyre grips the road with "
                "static friction. [[skid]]A skidding tyre slides, and sliding friction is weaker. [[shorter]]Keep "
                "the wheels turning, and you usually stop sooner, and you can still steer.", 0.50, "body"),
        ("n14", "[[pieces]]Now we have all the pieces. [[assemble]]Let us put them together.", 0.50, "body"),
    ]),
    ("P12", "falling and missing: rain, skydivers, the Space Station, the Moon", [
        ("z1", "[[rain]]Start with rain. [[cloud]]A raindrop falling two kilometres with no air would reach the "
               "ground at about two hundred metres per second: [[kmh700]]seven hundred kilometres an hour.", 1.00, "body"),
        ("z2", "[[real]]Real raindrops land at about nine metres per second.", 0.40, "body"),
        ("z3", "[[drag]]Air resistance grows as speed grows. [[balance]]Fall fast enough, and the drag equals the "
               "weight. [[netzero]]The net force is zero, [[law1b]]so by the first law the speed stops climbing. "
               "[[terminal]]That is terminal velocity.", 0.45, "body"),
        ("z4", "[[skydiver]]A skydiver falling belly-down tops out at about two hundred kilometres an hour. "
               "[[chute]]Open the parachute, the drag jumps above the weight, [[slows]]and the skydiver slows to a "
               "new terminal velocity of a few metres per second.", 0.45, "body"),
        ("z5", "[[iss]]Now the Space Station. [[floating]]Astronauts float, so it is tempting to think there is no "
               "gravity up there.", 0.60, "body"),
        ("z6", "[[height]]But the station orbits only about four hundred kilometres up, [[ninety]]where gravity is "
               "still about ninety percent as strong as on the ground.", 0.40, "body"),
        ("z7", "[[lift]]Picture a lift whose cable snaps. [[together]]You and the floor fall together. [[nopush]]The "
               "floor stops pushing on your feet, [[weightless]]and you feel weightless.", 0.45, "body"),
        ("z8", "[[scale]]Remember the scale: what we feel as weight is the normal force. [[zeron]]Take it away, and "
               "you float, while gravity pulls as hard as ever.", 0.40, "body"),
        ("z9", "[[sideways]]The station is that falling lift, moving sideways, very fast.", 0.45, "body"),
        ("z10", "[[throw]]Throw a ball sideways and it curves down to the ground. [[harder]]Throw harder, and it lands "
                "further away. [[curvature]]Throw hard enough, and the ground curves away beneath it as fast as it "
                "falls.", 0.45, "body"),
        ("z11", "[[orbit]]That is an orbit: [[forever]]falling forever, and always missing. [[speed]]At the station's "
                "height, it takes nearly twenty-eight thousand kilometres an hour.", 0.40, "body"),
        ("z12", "[[job]]Gravity is doing the centripetal job, like the string on the swinging ball.", 0.40, "body"),
        ("z13", "[[moonq]]And now, the Moon. [[guess]]Newton's boldest guess: the pull that drops an apple "
                "[[reach]]reaches all the way to the Moon, [[weaker]]only weaker with distance.", 0.70, "body"),
        ("z14", "[[sixty]]The Moon is about sixty times farther from Earth's centre than you are. [[square]]If "
                "gravity weakens with the square of distance, [[x3600]]it is three thousand six hundred times weaker "
                "out there.", 0.45, "body"),
        ("z15", "[[apple]]A dropped apple falls about four point nine metres in its first second. [[moon49]]So the "
                "Moon should fall four point nine metres, [[minute]]not in a second, but in a whole minute.", 0.45, "body"),
        ("z16", "[[check]]Now check that against the real Moon. [[data]]It circles once every twenty-seven point "
                "three days, three hundred and eighty-four thousand kilometres out. [[kms]]That is about one "
                "kilometre per second.", 0.50, "body"),
        ("z17", "[[v2r]]Speed squared over radius: [[a0027]]about zero point zero zero two seven metres per second "
                "squared.", 0.40, "body"),
        ("z18", "[[match]]The apple's gravity, weakened three thousand six hundred times, predicts the very same "
                "number.", 0.45, "body"),
        ("z19", "[[onesec]]In one second at that acceleration, the Moon falls [[mm14]]one point four millimetres "
                "toward us.", 0.55, "body"),
        ("z20", "[[km]]And in that same second it moves one kilometre sideways, [[drop]]just far enough for its "
                "curved path to bend down by that same one point four millimetres. [[misses]]It falls, and it misses. "
                "Every second, for billions of years.", 0.40, "body"),
        ("z21", "[[oneforce]]One force, one set of laws. [[apple2]]An apple, [[station]]a space station, "
                "[[moon2]]and the Moon. Only the sideways speed is different.", 0.60, "body"),
    ]),
    ("END", "bookend and the next question", [
        ("e1", "[[backbook]]Back to the book and the sheet of paper.", 0.90, "body"),
        ("e2", "[[recap]]Position, velocity, acceleration. Three laws. A handful of forces. [[enough]]That is enough "
               "to explain a falling sheet of paper, and the Moon.", 0.40, "body"),
        ("e3", "[[skipped]]But we skipped two of the most useful ideas in mechanics: [[energy]]energy, "
               "[[momentum]]and momentum. [[part2]]If you want a part two, tell us in the comments.", 0.50, "body"),
    ]),
]
