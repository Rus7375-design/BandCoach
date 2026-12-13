import numpy as np

from bandcoach.baseline import FEATURE_NAMES, BaselineModel, features, to_band


def test_features_known_essay():
    essay = "The cat sat. The cat ran away quickly!\n\nExtraordinary things happen."
    f = dict(zip(FEATURE_NAMES, features(essay)))
    assert f["word_count"] == 11
    assert f["avg_sentence_len"] == 11 / 3
    assert f["type_token_ratio"] == 9 / 11  # 9 distinct words out of 11
    assert f["n_paragraphs"] == 2
    assert f["long_word_share"] == 2 / 11  # quickly, extraordinary


def test_features_empty_essay():
    assert features("") == [0.0] * len(FEATURE_NAMES)


def test_baseline_predictions_are_valid_bands():
    essays = [("word " * (20 + 10 * i)).strip() + ". Another sentence here." for i in range(10)]
    bands = [4 + 0.5 * i for i in range(10)]
    pred = BaselineModel().fit(essays, bands).predict(essays + ["", "short"])
    assert ((pred >= 0) & (pred <= 9)).all()
    assert np.allclose(pred * 2, np.round(pred * 2))


def test_to_band():
    assert to_band(9.7) == 9.0
    assert to_band(-1) == 0.0
    assert to_band(6.26) == 6.5
    assert to_band(6.2) == 6.0
    assert list(to_band(np.array([5.74, 5.76]))) == [5.5, 6.0]
