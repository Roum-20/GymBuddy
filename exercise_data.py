"""Exercise seed data — all muscle groups with sub-target areas."""
# Format: (name, muscle_group, target_area, equipment, difficulty, sets, reps, video_url, gif_url, instructions, cal)
Y = "https://www.youtube.com/embed"
EXERCISES = [
    # ═══ CHEST ═══════════════════════════════════════════════════
    # Upper Chest
    ("Incline Push-Ups","chest","upper","bodyweight","beginner",3,"12-15",f"{Y}/cfns0GbPtsE",None,"Hands on elevated surface, push up targeting upper chest.",5.0),
    ("Incline Dumbbell Press","chest","upper","dumbbells","beginner",3,"10-12",f"{Y}/8iPEnn-ltC8",None,"Bench 30-45°. Press dumbbells from upper chest.",6.5),
    ("Incline Barbell Press","chest","upper","barbell","intermediate",4,"8-10",f"{Y}/SrqOu55lrYU",None,"Incline bench, grip shoulder-width, press up.",7.0),
    ("Low-to-High Cable Fly","chest","upper","cable","intermediate",3,"12-15",f"{Y}/Iwe6AmxVf7o",None,"Cables set low, fly upward to target upper chest.",5.5),
    # Middle Chest
    ("Push-Ups","chest","middle","bodyweight","beginner",3,"12-15",f"{Y}/IODxDxX7oi4",None,"Standard push-up. Core tight, lower chest to floor.",5.0),
    ("Dumbbell Bench Press","chest","middle","dumbbells","beginner",3,"10-12",f"{Y}/VmB1G1K7v94",None,"Flat bench, press dumbbells from chest level.",6.0),
    ("Barbell Bench Press","chest","middle","barbell","beginner",4,"8-10",f"{Y}/rT7DgCr-3pg",None,"Flat bench, grip shoulder-width, press up.",7.0),
    ("Cable Chest Fly","chest","middle","cable","intermediate",3,"12-15",f"{Y}/Iwe6AmxVf7o",None,"Cables at chest height, squeeze handles together.",5.5),
    ("Dumbbell Chest Fly","chest","middle","dumbbells","advanced",4,"10-12",f"{Y}/eozdVDA78K0",None,"Flat bench, arc dumbbells wide then squeeze together.",6.0),
    # Lower Chest
    ("Decline Push-Ups","chest","lower","bodyweight","intermediate",3,"12-15",f"{Y}/SKPab2YC8BE",None,"Feet elevated, targets lower chest fibers.",6.5),
    ("Chest Dips","chest","lower","bodyweight","intermediate",3,"8-12",f"{Y}/2z8JmcrW-As",None,"Parallel bars, lean forward. Lower until arms parallel.",7.0),
    ("Decline Dumbbell Press","chest","lower","dumbbells","intermediate",3,"10-12",f"{Y}/LfyQBUKR8SE",None,"Decline bench, press dumbbells targeting lower chest.",6.5),
    ("High-to-Low Cable Fly","chest","lower","cable","advanced",3,"12-15",f"{Y}/Iwe6AmxVf7o",None,"Cables set high, fly downward for lower chest.",5.5),
    # ═══ TRICEPS ═════════════════════════════════════════════════
    ("Diamond Push-Ups","triceps","long head","bodyweight","beginner",3,"8-12",f"{Y}/J0DnG1_S3bg",None,"Hands diamond shape, elbows close to body.",5.5),
    ("Tricep Dips (Bench)","triceps","all heads","bodyweight","beginner",3,"10-15",f"{Y}/0326dy_-CzM",None,"Hands on bench behind, lower body then press up.",5.0),
    ("Dumbbell Tricep Extension","triceps","long head","dumbbells","beginner",3,"10-12",f"{Y}/nRiJVZDpdL0",None,"One dumbbell overhead, lower behind head, extend.",4.5),
    ("Tricep Kickbacks","triceps","lateral head","dumbbells","beginner",3,"12-15",f"{Y}/6SS6K3lAwZ8",None,"Bent over, extend arm back squeezing tricep.",4.0),
    ("Cable Tricep Pushdowns","triceps","lateral head","cable","beginner",3,"12-15",f"{Y}/2-LAMcpzODU",None,"Push cable down, elbows pinned. Squeeze at bottom.",4.0),
    ("Overhead Cable Extension","triceps","long head","cable","intermediate",3,"12-15",f"{Y}/kiuVA0gs3EI",None,"Face away from cable, extend overhead.",4.5),
    ("Skull Crushers","triceps","all heads","barbell","intermediate",3,"10-12",f"{Y}/d_KZxkY_0cM",None,"Lie flat, lower bar to forehead, extend up.",5.5),
    ("Close-Grip Bench Press","triceps","all heads","barbell","advanced",4,"8-10",f"{Y}/nEF0bv2FW94",None,"Narrow grip bench press, elbows tucked.",6.5),
    # ═══ BACK ════════════════════════════════════════════════════
    # Upper Back (traps/rhomboids)
    ("Face Pulls","back","upper","cable","beginner",3,"15-20",f"{Y}/rep-qVOkqgk",None,"Pull rope to face, squeeze rear delts and traps.",4.0),
    ("Dumbbell Shrugs","back","upper","dumbbells","beginner",3,"12-15",f"{Y}/cJRVVxmytaM",None,"Hold dumbbells, shrug shoulders up to ears.",3.5),
    ("Barbell Shrugs","back","upper","barbell","intermediate",4,"10-12",f"{Y}/cJRVVxmytaM",None,"Heavy barbell, shrug and hold at top.",4.0),
    # Middle Back (rhomboids)
    ("Superman Hold","back","middle","bodyweight","beginner",3,"20-30s",f"{Y}/z6PJMT2y8GQ",None,"Face down, lift arms and legs off ground.",3.0),
    ("Dumbbell Rows","back","middle","dumbbells","beginner",3,"10-12",f"{Y}/pYcpY20QaE8",None,"Hinge at hips, pull dumbbell to hip. Squeeze.",5.5),
    ("Barbell Bent-Over Rows","back","middle","barbell","beginner",4,"8-10",f"{Y}/9efgcAjQe7E",None,"Hinge forward, pull barbell to lower chest.",6.5),
    ("Seated Cable Row","back","middle","cable","beginner",3,"10-12",f"{Y}/GZbfZ033f74",None,"Pull handle to torso, squeeze shoulder blades.",5.0),
    ("T-Bar Rows","back","middle","barbell","advanced",4,"8-10",f"{Y}/j3Igk5nyZE4",None,"Straddle barbell, row with V-grip handle.",7.5),
    # Lower Back (lats)
    ("Pull-Ups","back","lats","bodyweight","intermediate",3,"6-10",f"{Y}/eGo4IYlbE5g",None,"Overhand grip, pull chin above bar.",7.0),
    ("Inverted Rows","back","lats","bodyweight","beginner",3,"8-12",f"{Y}/dQqApCGd5Ss",None,"Hang below bar, pull chest to bar.",5.0),
    ("Lat Pulldown","back","lats","cable","beginner",3,"10-12",f"{Y}/CAwf7n6Luuc",None,"Pull bar to upper chest. Squeeze lats.",5.0),
    ("Weighted Pull-Ups","back","lats","bodyweight","advanced",4,"5-8",f"{Y}/ua9-LIRFN5M",None,"Pull-ups with added weight belt.",8.5),
    # ═══ BICEPS ══════════════════════════════════════════════════
    ("Chin-Ups","biceps","both heads","bodyweight","intermediate",3,"6-10",f"{Y}/brhRXlOhWME",None,"Underhand grip pull-up, great bicep builder.",6.0),
    ("Dumbbell Bicep Curls","biceps","both heads","dumbbells","beginner",3,"10-12",f"{Y}/ykJmrZ5v0Oo",None,"Curl up, elbows pinned to sides.",4.0),
    ("Hammer Curls","biceps","brachialis","dumbbells","beginner",3,"10-12",f"{Y}/zC3nLlEvin4",None,"Neutral grip curl. Targets brachialis.",4.0),
    ("Barbell Curls","biceps","both heads","barbell","beginner",3,"10-12",f"{Y}/kwG2ipFRgfo",None,"Underhand grip, curl up. Control negative.",4.5),
    ("Concentration Curls","biceps","short head","dumbbells","intermediate",3,"10-12",f"{Y}/0AUGkch3tzc",None,"Seated, elbow on inner thigh. Isolate bicep.",4.5),
    ("Cable Curls","biceps","both heads","cable","beginner",3,"12-15",f"{Y}/NFzpSqYmFJ4",None,"Curl cable bar up, constant tension.",4.0),
    ("Incline Dumbbell Curl","biceps","long head","dumbbells","advanced",3,"10-12",f"{Y}/soxrZlIl35U",None,"Incline bench curl for full stretch on long head.",4.5),
    ("Preacher Curls","biceps","short head","barbell","advanced",3,"10-12",f"{Y}/fIWP-FRFNU0",None,"Arms on preacher pad, strict curl isolation.",5.0),
    # ═══ SHOULDERS ═══════════════════════════════════════════════
    # Front Delts
    ("Pike Push-Ups","shoulders","front","bodyweight","beginner",3,"8-12",f"{Y}/sposDXWEB0A",None,"Hips high, press up targeting front delts.",5.5),
    ("Dumbbell Shoulder Press","shoulders","front","dumbbells","beginner",3,"10-12",f"{Y}/qEwKCR5JCog",None,"Press dumbbells overhead from shoulders.",6.0),
    ("Barbell Overhead Press","shoulders","front","barbell","intermediate",4,"6-8",f"{Y}/2yjwXTZQDDI",None,"Press barbell from shoulders to overhead.",7.0),
    ("Arnold Press","shoulders","front","dumbbells","advanced",4,"8-10",f"{Y}/6Z15_WdXmVw",None,"Rotate palms while pressing overhead.",7.0),
    ("Front Raises","shoulders","front","dumbbells","beginner",3,"12-15",f"{Y}/sOcYlBI85hc",None,"Raise dumbbells in front to shoulder height.",4.0),
    # Side Delts
    ("Lateral Raises","shoulders","side","dumbbells","beginner",3,"12-15",f"{Y}/3VcKaXpzqRo",None,"Raise arms out to sides to shoulder height.",4.5),
    ("Cable Lateral Raises","shoulders","side","cable","intermediate",3,"12-15",f"{Y}/PPrzBWGfS50",None,"Single arm lateral raise with cable tension.",4.5),
    # Rear Delts
    ("Reverse Fly","shoulders","rear","dumbbells","beginner",3,"12-15",f"{Y}/ttvfGg9d76c",None,"Bent over, fly dumbbells out squeezing rear delts.",4.0),
    ("Band Pull-Aparts","shoulders","rear","bodyweight","beginner",3,"15-20",f"{Y}/aqMSn5fzrRk",None,"Pull resistance band apart at chest height.",3.0),
    ("Handstand Hold (Wall)","shoulders","front","bodyweight","intermediate",3,"15-30s",f"{Y}/MIpkCMAYKl4",None,"Kick to handstand against wall. Hold.",6.0),
    ("Handstand Push-Ups","shoulders","front","bodyweight","advanced",3,"5-8",f"{Y}/sGg3eNFmJvY",None,"Wall-supported handstand, lower and press.",9.0),
    # ═══ ABS (CORE) ══════════════════════════════════════════════
    # Upper Abs
    ("Crunches","abs","upper","bodyweight","beginner",3,"15-20",f"{Y}/Xyd_fa5zoEU",None,"Curl shoulders off floor, squeeze upper abs.",3.5),
    ("Cable Crunches","abs","upper","cable","intermediate",3,"15-20",f"{Y}/AV5PmrYoxlQ",None,"Kneel at cable, crunch down squeezing abs.",4.5),
    # Lower Abs
    ("Leg Raises","abs","lower","bodyweight","beginner",3,"12-15",f"{Y}/JB2oyawG9KI",None,"Lie flat, raise legs to 90° keeping back flat.",4.5),
    ("Hanging Leg Raises","abs","lower","bodyweight","intermediate",3,"10-12",f"{Y}/hdng3Nm1x_E",None,"Hang from bar, raise legs to 90°.",6.0),
    ("Mountain Climbers","abs","lower","bodyweight","beginner",3,"20-30",f"{Y}/nmwgirgXLYM",None,"Plank, drive knees to chest alternately.",6.0),
    ("Dragon Flags","abs","lower","bodyweight","advanced",3,"5-8",f"{Y}/moyFIvRrS0s",None,"On bench, raise body like a lever. Extreme.",9.0),
    # Obliques
    ("Bicycle Crunches","abs","obliques","bodyweight","beginner",3,"15-20 each",f"{Y}/9FGilxCbdz8",None,"Elbow to opposite knee, rotating torso.",4.5),
    ("Russian Twists","abs","obliques","dumbbells","beginner",3,"15-20",f"{Y}/wkD8rjkodUI",None,"Seated lean back, rotate with weight.",4.5),
    ("Cable Woodchops","abs","obliques","cable","intermediate",3,"12-15 each",f"{Y}/pAplQXk3dkU",None,"Pull cable diagonally with rotation.",5.0),
    # Core Stability
    ("Plank","abs","core","bodyweight","beginner",3,"30-60s",f"{Y}/ASdvN_XEl_c",None,"Forearm plank. Body straight. Brace core.",4.0),
    ("Dead Bug","abs","core","bodyweight","beginner",3,"10-12 each",f"{Y}/4XLEnwUr1d8",None,"On back, extend opposite arm and leg.",3.5),
    ("Ab Wheel Rollouts","abs","core","dumbbells","advanced",3,"8-12",f"{Y}/rqiTPl9SRfA",None,"Roll wheel forward from kneeling, full extension.",7.0),
    # ═══ LEGS ════════════════════════════════════════════════════
    # Quads
    ("Bodyweight Squats","legs","quads","bodyweight","beginner",3,"15-20",f"{Y}/aclHkVaku9U",None,"Sit back and down, keep chest up.",6.0),
    ("Barbell Squats","legs","quads","barbell","beginner",4,"8-10",f"{Y}/ultWZbUMPL8",None,"Bar on upper back, squat below parallel.",8.0),
    ("Dumbbell Lunges","legs","quads","dumbbells","beginner",3,"10-12 each",f"{Y}/D7KaRcUTQeE",None,"Step forward, lower back knee to floor.",6.5),
    ("Leg Press","legs","quads","machine","beginner",3,"10-12",f"{Y}/IZxyjW7MPJQ",None,"Press platform away. Don't lock knees.",7.0),
    ("Bulgarian Split Squats","legs","quads","dumbbells","intermediate",3,"10-12 each",f"{Y}/2C-uNgKwPLE",None,"Rear foot on bench, lower front thigh parallel.",7.0),
    ("Pistol Squats","legs","quads","bodyweight","advanced",3,"5-8 each",f"{Y}/qDcniqddTeE",None,"Single-leg squat, other leg extended.",9.0),
    # Hamstrings
    ("Romanian Deadlift","legs","hamstrings","barbell","intermediate",3,"10-12",f"{Y}/7j-2w4-P14I",None,"Hinge at hips, feel hamstring stretch.",6.5),
    ("Dumbbell Romanian Deadlift","legs","hamstrings","dumbbells","beginner",3,"10-12",f"{Y}/7j-2w4-P14I",None,"Same as barbell RDL but with dumbbells.",6.0),
    ("Nordic Curls","legs","hamstrings","bodyweight","advanced",3,"5-8",f"{Y}/d3oFgLyO8JI",None,"Kneel, slowly lower body forward. Hamstring eccentric.",8.0),
    # Glutes
    ("Glute Bridges","legs","glutes","bodyweight","beginner",3,"15-20",f"{Y}/OUgsJ8-Vi0E",None,"Drive hips up, squeeze glutes at top.",4.0),
    ("Barbell Hip Thrust","legs","glutes","barbell","intermediate",4,"8-12",f"{Y}/SEdqd1n0cvg",None,"Back on bench, thrust barbell up on hips.",7.5),
    ("Wall Sit","legs","quads","bodyweight","beginner",3,"30-45s",f"{Y}/y-wV4Lk-Bm4",None,"Back to wall, thighs parallel. Hold.",4.0),
    # Calves
    ("Standing Calf Raises","legs","calves","bodyweight","beginner",3,"15-20",f"{Y}/gwLzBJYoWlI",None,"Rise onto toes, squeeze calves at top.",3.0),
    ("Dumbbell Calf Raises","legs","calves","dumbbells","beginner",3,"15-20",f"{Y}/wxwY7GXxA4s",None,"Hold dumbbells, rise onto toes on a step.",3.5),
    ("Seated Calf Raises","legs","calves","machine","intermediate",3,"15-20",f"{Y}/JbyjNymZODo",None,"Seated machine, raise heels focusing on soleus.",3.5),
    # ═══ FOREARMS ════════════════════════════════════════════════
    ("Wrist Curls","forearms","flexors","dumbbells","beginner",3,"15-20",f"{Y}/7jLzRbGLjig",None,"Forearms on knees, curl wrists up with dumbbells.",3.0),
    ("Reverse Wrist Curls","forearms","extensors","dumbbells","beginner",3,"15-20",f"{Y}/F6hHxOMBe38",None,"Forearms on knees, curl wrists up palms down.",3.0),
    ("Farmer's Walk","forearms","grip","dumbbells","beginner",3,"30-40s",f"{Y}/Fkzk_RqlYmc",None,"Hold heavy dumbbells, walk with good posture.",5.0),
    ("Dead Hang","forearms","grip","bodyweight","beginner",3,"20-45s",f"{Y}/dQqApCGd5Ss",None,"Hang from pull-up bar as long as possible.",3.0),
    ("Reverse Barbell Curl","forearms","brachioradialis","barbell","intermediate",3,"12-15",f"{Y}/nRiJVZDpdL0",None,"Overhand grip barbell curl, forearm focus.",4.0),
    ("Plate Pinch Hold","forearms","grip","dumbbells","advanced",3,"20-30s",f"{Y}/Fkzk_RqlYmc",None,"Pinch two plates together, hold for time.",3.5),
]
