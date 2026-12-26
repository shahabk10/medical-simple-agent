from src.medical_agent import assess


def test_red_flag_is_urgent():
    assert assess("I have chest pain")["urgent"] is True


def test_general_question_not_urgent():
    r = assess("How much water should I drink?")
    assert r["urgent"] is False and r["disclaimer"]
