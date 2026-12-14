#!/usr/bin/env python3
"""Populate Chapter 3 Part 1 (pp. 25-36) translations into translations/ch03.json."""

from __future__ import annotations

import json
from pathlib import Path

# (page, source_substring, target_html, extra_dict)
TRANSLATIONS: list[tuple[int, str, str, dict]] = [
    (25, "Chapter 3 Training", "3장 훈련", {}),
    (
        25,
        "As introduced in § 1.1, training a model consists",
        "§ 1.1에서 소개했듯이 모델을 훈련하는 것은 훈련 집합 <i>D</i>에서 예측기 <i>f</i>(·; <i>w</i>)의 성능을 반영하는 손실 <i>L</i>(<i>w</i>)를 최소화하는 과정이다.",
        {"allow_replace": True},
    ),
    (
        25,
        "Since models are usually extremely complex",
        "모델은 대개 극도로 복잡하고 모델의 성능이 손실을 얼마나 잘 최소화하느냐에 직결되므로, 이러한 최소화는 연산적·수학적 난제를 모두 수반하는 핵심 과제이다.",
        {},
    ),
    (26, "3.1 Losses", "3.1 손실 함수", {}),
    (
        26,
        "The example of the mean squared",
        "식 1.1의 <u>평균 제곱 오차(mean squared error)</u>는 연속값을 예측할 때 사용하는 표준 손실 함수이다.",
        {},
    ),
    (
        26,
        "For density modeling, the standard loss is the likelihood",
        "밀도 모델링의 표준 손실 함수는 데이터의 가능도이다. <i>f</i>(<i>x</i>; <i>w</i>)를 정규화된 로그 확률 또는 로그 밀도로 해석한다면, 손실은 훈련 샘플 전체에 대한 그 값의 합에 음수를 취한 것이며 이는 데이터셋의 가능도에 해당한다.",
        {"allow_replace": True},
    ),
    (26, "Cross-entropy", "교차 엔트로피", {"allow_replace": True}),
    (
        26,
        "the usual strategy is that the output of the model",
        "<u>분류(classification)</u>에서 일반적인 전략은 모델의 출력이 각 클래스 <i>y</i>당 하나의 성분 <i>f</i>(<i>x</i>; <i>w</i>)<sub>y</sub>를 갖는 벡터가 되도록 하는 것이며, 이는 정규화되지 않은 확률의 로그, 즉 <u>로짓(logit)</u>으로 해석된다.",
        {"allow_replace": True},
    ),
    (
        26,
        "With X the input signal and Y the class to pre-",
        "입력 신호를 <i>X</i>, 예측할 클래스를 <i>Y</i>라 하면, <i>f</i>로부터 <u>사후 확률(posterior probabilities)</u>의 추정치를 다음과 같이 계산할 수 있다:",
        {"allow_replace": True, "merge_with_next": True},
    ),
    (
        26,
        "This expression is generally called",
        "이 식은 일반적으로 로짓의 <u>소프트맥스(softmax)</u>, 또는 더 정확하게는 <u>softargmax</u>라 불린다.",
        {},
    ),
    (
        27,
        "To be consistent with this interpretation",
        "이러한 해석과 일관되도록 모델은 실제 클래스의 확률을 최대화하도록, 즉 다음과 같이 표현되는 <u>교차 엔트로피(cross-entropy)</u>를 최소화하도록 훈련되어야 한다:",
        {},
    ),
    (27, "Contrastive loss", "대조 손실", {"allow_replace": True}),
    (
        27,
        "In certain setups, even though the value to be predicted",
        "어떤 설정에서는 예측할 값이 연속적이더라도 지도 신호가 순위 제약 형태로 주어진다. 대표적인 분야가 <u>거리 학습(metric learning)</u>으로, 목표는 특정 의미적 클래스에 속한 샘플 <i>x</i><sub>a</sub>가 다른 클래스의 샘플 <i>x</i><sub>c</sub>보다 같은 클래스의 임의의 샘플 <i>x</i><sub>b</sub>에 더 가깝도록 샘플 간 거리 척도를 학습하는 것이다. 예를 들어 <i>x</i><sub>a</sub>와 <i>x</i><sub>b</sub>는 특정 인물의 두 사진이고 <i>x</i><sub>c</sub>는 다른 사람의 사진일 수 있다.",
        {"allow_replace": True},
    ),
    (
        27,
        "The standard approach for such cases is to minimize",
        "이러한 경우의 표준 접근법은 <u>대조 손실(contrastive loss)</u>을 최소화하는 것이다. 예를 들어 <i>y</i><sub>a</sub> = <i>y</i><sub>b</sub> ≠ <i>y</i><sub>c</sub>인 삼중쌍 (<i>x</i><sub>a</sub>, <i>x</i><sub>b</sub>, <i>x</i><sub>c</sub>)에 대해 다음 값의 합을 최소화한다:",
        {"allow_replace": True},
    ),
    (
        28,
        "that ya = yb",
        "",
        {"allow_replace": False},
    ),
    (
        28,
        "This quantity will be strictly positive unless",
        "이 양은 <i>f</i>(<i>x</i><sub>a</sub>, <i>x</i><sub>c</sub>; <i>w</i>) ≥ 1 + <i>f</i>(<i>x</i><sub>a</sub>, <i>x</i><sub>b</sub>; <i>w</i>)가 아닌 한 엄격히 양수가 된다.",
        {"allow_replace": True},
    ),
    (28, "Engineering the loss", "손실 함수 설계", {"allow_replace": True}),
    (
        28,
        "Usually, the loss minimized during training is not",
        "보통 훈련 중에 최소화하는 손실은 궁극적으로 최적화하려는 실제 지표 그 자체가 아니라, 최적 모델 파라미터를 찾기 더 쉬운 대리(proxy) 지표이다. 예를 들어 실제 성능 척도는 분류 오차율이지만, 분류 오차율은 § 3.3에서 볼 핵심 요건인 유의미한 기울기가 없으므로 분류의 표준 손실로 교차 엔트로피를 사용한다.",
        {},
    ),
    (
        28,
        "It is also possible to add terms to the loss",
        "특정 파라미터 구성을 선호하도록 모델의 학습 가능한 파라미터 자체에 의존하는 항을 손실에 추가할 수도 있다.",
        {},
    ),
    (
        28,
        "regularization, for instance, consists of adding",
        "예를 들어 <u>가중치 감쇠(weight decay)</u> 정규화는 파라미터 제곱합에 비례하는 항을 손실에 더하는 방식이다. 이는 파라미터에 가우시안 베이즈 사전 분포를 두는 것으로 해석할 수 있으며, 더 작은 값을 선호함으로써 데이터의 영향을 줄인다. 이는 훈련",
        {},
    ),
    (
        29,
        "ing set, but reduces the gap between",
        "집합에서의 성능은 떨어뜨리지만, 훈련 성능과 새롭고 보지 못한 데이터에서의 성능 간 격차를 줄여 준다.",
        {},
    ),
    (30, "3.2 Autoregressive models", "3.2 자기회귀 모델", {}),
    (
        30,
        "A key class of methods, particularly for dealing",
        "특히 자연어 처리와 컴퓨터 비전에서 이산 시퀀스를 다루는 핵심 방법론군 중 하나가 <u>자기회귀 모델(autoregressive models)</u>이다.",
        {},
    ),
    (30, "The chain rule for probabilities", "확률의 연쇄 법칙", {"allow_replace": True}),
    (
        30,
        "Such models put to use the chain rule",
        "이러한 모델은 확률론의 연쇄 법칙을 활용한다:",
        {},
    ),
    (
        30,
        "Although this decomposition is valid for a random",
        "이 분해는 임의의 확률 시퀀스에 대해 성립하지만, 특히 관심 신호가 유한한 <u>어휘(vocabulary)</u> {1, …, <i>K</i>}에서 추출된 <u>토큰(tokens)</u> 시퀀스일 때 매우 효율적이다.",
        {"allow_replace": True},
    ),
    (
        30,
        "With the convention that the additional token",
        "추가 토큰 ∅이 '알 수 없는' 값을 나타낸다는 규약을 두면, 사건 {<i>X</i><sub>1</sub> = <i>x</i><sub>1</sub>, …, <i>X</i><sub>t</sub> = <i>x</i><sub>t</sub>}를 벡터 (<i>x</i><sub>1</sub>, …, <i>x</i><sub>t</sub>, ∅, …, ∅)로 표현할 수 있다.",
        {"allow_replace": True, "merge_with_next": True},
    ),
    (31, "Then, a model", "그러면 모델", {}),
    (
        31,
        "which, given such an input, computes a vector",
        "은 이러한 입력이 주어졌을 때 다음에 해당하는 <i>K</i>개의 <u>로짓(logits)</u> 벡터 <i>l</i><sub>t</sub>를 계산하여,",
        {"allow_replace": True},
    ),
    (
        31,
        "allows to sample one token given the previous ones.",
        "이전 토큰들이 주어졌을 때 다음 토큰 하나를 샘플링할 수 있게 한다.",
        {},
    ),
    (
        31,
        "The chain rule ensures that by sampling",
        "연쇄 법칙에 따라 이전에 샘플링된 <i>x</i><sub>1</sub>, …, <i>x</i><sub>t−1</sub>이 주어졌을 때 <i>T</i>개의 토큰 <i>x</i><sub>t</sub>를 하나씩 차례로 샘플링하면 결합 분포를 따르는 시퀀스를 얻을 수 있다. 이것이 바로 <u>자기회귀(autoregressive)</u> 생성 모델이다.",
        {"allow_replace": True},
    ),
    (
        31,
        "Training such a model can be done by minimizing",
        "이러한 모델의 훈련은 훈련 시퀀스와 시점 전체에 걸쳐 다음 <u>교차 엔트로피 손실(cross-entropy loss)</u>의 합을 최소화함으로써 수행할 수 있으며,",
        {},
    ),
    (
        31,
        "which is formally equivalent to maximizing",
        "이는 형식적으로 실제 <i>x</i><sub>t</sub>들의 가능도를 최대화하는 것과 동치이다.",
        {"allow_replace": True},
    ),
    (
        31,
        "The value that is classically monitored is not",
        "전통적으로 모니터링하는 값은 교차 엔트로피 자체가 아니라 교차 엔트로피의 지수 값으로 정의되는 <u>혼잡도(perplexity)</u>이다. 이는 같은 엔트로피를 갖는 균등 분포의 값 개수에 해당하므로 일반적으로 해석하기가 더 쉽다.",
        {},
    ),
    (
        32,
        "Figure 3.1: An autoregressive model",
        "그림 3.1: 자기회귀 모델 <i>f</i>가 입력 시퀀스의 시점 <i>x</i><sub>t</sub>가 <i>s</i> > <i>t</i>일 때만 예측 로짓 <i>l</i><sub>s</sub>에 영향을 미치면(파란 화살표) 인과적(causal)이라 한다. 이를 통해 훈련 중 한 번의 패스로 모든 시점의 분포를 계산할 수 있다. 그러나 샘플링 시에는 <i>l</i><sub>t</sub>와 <i>x</i><sub>t</sub>를 순차적으로 계산하며 <i>l</i><sub>t</sub>로부터 <i>x</i><sub>t</sub>를 샘플링한다(빨간 화살표).",
        {"allow_replace": True},
    ),
    (32, "Causal models", "인과적 모델", {"allow_replace": True}),
    (
        32,
        "The training procedure we just described requires",
        "방금 설명한 훈련 절차는 각 <i>t</i>마다 서로 다른 입력을 필요로 하므로, <i>t</i> < <i>t</i>′에 대해 수행된 연산의 상당 부분이 <i>t</i>′에서 반복된다. <i>T</i>가 종종 수백에서 수천에 달하므로 이는 극도로 비효율적이다.",
        {"allow_replace": True},
    ),
    (
        32,
        "The standard strategy to address this issue",
        "이 문제를 해결하는 표준 전략은 모든 로짓 벡터 <i>l</i><sub>1</sub>, …, <i>l</i><sub>T</sub>를 한 번에 예측하는 모델 <i>f</i>를 설계하는 것이다:",
        {"allow_replace": True},
    ),
    (
        33,
        "but with a computational structure such that",
        "단, <i>x</i><sub>t</sub>에 대해 계산된 로짓 <i>l</i><sub>t</sub>가 입력값 <i>x</i><sub>1</sub>, …, <i>x</i><sub>t−1</sub>에만 의존하도록 연산 구조를 설계한다.",
        {"allow_replace": True},
    ),
    (
        33,
        "Such a model is called causal",
        "이러한 모델은 시계열의 경우 미래가 과거에 영향을 미치지 않도록 한다는 점에서 그림 3.1과 같이 <u>인과적(causal)</u>이라 불린다.",
        {},
    ),
    (
        33,
        "The consequence is that the output at every position",
        "그 결과 모든 위치에서의 출력은 해당 위치를 제외한 이전 입력만 주어졌을 때 얻을 출력과 동일해진다. 훈련 중에는 전체 시퀀스에 대한 출력을 한 번에 계산해 그 시퀀스의 모든 토큰에 대한 예측 확률을 최대화할 수 있으며, 이는 다시 토큰별 교차 엔트로피의 합을 최소화하는 문제로 귀결된다.",
        {},
    ),
    (
        33,
        "Note that, for the sake of simplicity",
        "단순화를 위해 여기서는 <i>f</i>가 고정 길이 <i>T</i>의 시퀀스에서 동작하는 것으로 정의했다. 그러나 § 5.3에서 살펴볼 트랜스포머 등 실제로 사용되는 모델은 임의 길이의 시퀀스를 처리할 수 있다.",
        {"allow_replace": True},
    ),
    (33, "Tokenizer", "토크나이저", {"allow_replace": True}),
    (
        33,
        "One important technical detail when dealing",
        "자연어를 다룰 때 중요한 기술적 세부 사항 중 하나는 토큰 표현 방식이 개별 기호라는 가장 세밀한 단위에서부터",
        {},
    ),
    (
        34,
        "to entire words. The conversion to and from",
        "전체 단어에 이르기까지 여러 수준으로 이루어질 수 있다는 점이다. 토큰 표현으로의 변환과 역변환은 <u>토크나이저(tokenizer)</u>라 불리는 별도의 알고리즘이 수행한다.",
        {},
    ),
    (
        34,
        "A standard method is the Byte Pair",
        "표준 방법 중 하나는 문자 그룹을 계층적으로 병합해 토큰을 구성하는 <u>바이트 페어 인코딩(BPE, Byte Pair Encoding)</u> [Sennrich et al., 2015]이다. 이는 길이는 다르지만 빈도가 비슷한 단어 조각을 나타내는 토큰을 얻는 것을 목표로 하며, 자주 등장하는 긴 조각과 드문 개별 기호 모두에 토큰을 할당한다.",
        {},
    ),
    (35, "3.3 Gradient descent", "3.3 경사 하강법", {}),
    (
        35,
        "Except in specific cases like the linear regression",
        "§ 1.2에서 본 선형 회귀 같은 특수한 경우를 제외하면 최적 파라미터 <i>w</i><sup>*</sup>는 닫힌 형태의 식을 갖지 않는다. 일반적인 경우 함수를 최소화하기 위해 선택하는 도구는 <u>경사 하강법(gradient descent)</u>이다. 파라미터를 무작위 <i>w</i><sub>0</sub>로 초기화한 뒤, 파라미터에 대한 손실의 기울기를 계산하고 그 일부를 빼는 <u>기울기 단계(gradient steps)</u>를 반복하며 추정치를 개선한다:",
        {"allow_replace": True},
    ),
    (
        35,
        "This procedure corresponds to moving the current",
        "이 절차는 그림 3.2에 나타난 것처럼 현재 추정치를 <i>L</i>(<i>w</i>)를 국소적으로 가장 크게 줄이는 방향으로 조금씩 이동시키는 것에 해당한다.",
        {"allow_replace": True},
    ),
    (35, "Learning rate", "학습률", {"allow_replace": True}),
    (
        35,
        "is called the learn ing rate",
        "<u>하이퍼파라미터</u> <i>η</i>는 <u>학습률(learning rate)</u>이라 불린다. 이는 최소화가 얼마나 빠르게 진행되는지 조절하는 양수 값이며 신중하게 선택해야 한다.",
        {"allow_replace": True},
    ),
    (
        35,
        "If it is too small, the optimization will be slow",
        "학습률이 너무 작으면 최적화가 기껏해야 매우 느려지고, 일찍 <u>국소 최솟값(local minimum)</u>에 갇힐 수 있다. 반대로 너무 크면 최적화가",
        {},
    ),
    (
        36,
        "Figure 3.2: At every point",
        "그림 3.2: 모든 점 <i>w</i>에서 기울기 ∇<i>L</i>|<sub>w</sub>(<i>w</i>)는 <i>L</i>의 증가를 최대화하는 방향이며 등고선에 직교한다(위). 경사 하강법은 매 단계마다 기울기의 일부를 빼면서 <i>L</i>(<i>w</i>)를 반복적으로 최소화하며, 그 결과 가장 가파른 하강 경로를 따라가는 궤적을 만든다(아래).",
        {"allow_replace": True},
    ),
]


def main() -> int:
    path = Path("translations/ch03.json")
    records = json.loads(path.read_text(encoding="utf-8"))

    matched = 0
    for page, substr, target, extra in TRANSLATIONS:
        hits = [
            (idx, r)
            for idx, r in enumerate(records)
            if r["page"] == page and substr in r["source"]
        ]
        if len(hits) != 1:
            raise RuntimeError(f"Expected 1 match for (page={page}, {substr!r}), got {len(hits)}")
        idx, rec = hits[0]
        rec["target"] = target
        extra_copy = dict(extra)
        if extra_copy.pop("merge_with_next", False):
            nxt = records[idx + 1]
            b1, b2 = rec["bbox"], nxt["bbox"]
            rec["bbox"] = [
                round(min(b1[0], b2[0]), 2),
                round(min(b1[1], b2[1]), 2),
                round(max(b1[2], b2[2]), 2),
                round(max(b1[3], b2[3]), 2),
            ]
            nxt["allow_replace"] = False
            nxt["target"] = ""
        rec.update(extra_copy)
        matched += 1

    path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {matched} entries (pp. 25-36) in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
