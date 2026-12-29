Q = []
def add(topic, level, q, options, expect=None, explanation="", answer=None, cs=None, java=None, py=None, cpp=None):
    d = {"topic": topic, "level": level, "q": q, "options": options, "explanation": explanation}
    if cs:
        d["code"] = {"cs": cs, "java": java, "py": py, "cpp": cpp}; d["expect"] = expect
        d["answer"] = options.index(expect)
    else:
        d["answer"] = answer
    Q.append(d)
