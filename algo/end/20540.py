mbti = input().strip()

mbti_reverse = {"I":"E",
                "E":"I",
                "N":"S",
                "S":"N",
                "T":"F",
                "F":"T",
                "P":"J",
                "J":"P"
               }

for s in mbti:
    print(mbti_reverse[s],end='')
        