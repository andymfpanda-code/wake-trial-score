# Wake trial score

An offline, dependency-free scorer for labelled wake-word detector trials. A timeout is not a correct rejection. The tool reports the number of attempted positives and negatives alongside successful detections, false activations, errors and timeouts. It does not record audio, recognize speech, load a model, control a computer, or claim to benchmark any vendor.

## Run (Python 3.9+)
```
python score.py sample.json
python -m unittest -v
```

Input: a nonempty JSON array, one object per attempt. Unique nonempty string id, boolean expected, status (decoded/timeout/error), predicted (true/false when decoded, otherwise null). Use a new file per detector and compare identical IDs. All included observations are synthetic examples for testing the scorer, not real measurements. Successful hits count only positive trials. False activations count only decoded negative trials with a positive prediction. Missing results must not be dropped. No network or third-party modules required.

## По-русски
Стенд считает результаты готовых испытаний голосового пробуждения. Синтетический пример показывает, почему тайм-аут нельзя записывать в успешный отрицательный ответ. Для своих записей используйте произвольные идентификаторы без текста сказанных фраз. Стенд не вызывает микрофон и не обучает модель.

## Distribution note
Private release candidate: original code and synthetic example only. No third-party model, runtime, recordings or training corpus are included. Distribution license has not yet been selected.
