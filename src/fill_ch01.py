#!/usr/bin/env python3
"""Populate Chapter 1 (pp. 11-19) translations into translations/ch01.json."""

from __future__ import annotations

import json
from pathlib import Path

# Keyed by (page, normalized source substring) per PRD 4.1
TRANSLATIONS: list[tuple[int, str, str, dict]] = [
    (
        11,
        "Chapter 1 Machine Learning",
        "1장 기계학습",
        {},
    ),
    (
        11,
        "belongs historically to the larger field",
        "<u>딥러닝(deep learning)</u>은 데이터로부터 표현을 학습하는 방법을 다룬다는 점에서 역사적으로 통계적 <u>기계학습(machine learning)</u>이라는 더 넓은 분야에 속한다. 관련 기법은 원래 <u>인공 신경망(artificial neural network)</u>에서 비롯되었으며, '심층(deep)'이라는 수식어는 모델이 사상(mapping)을 길게 합성한 구조이며 이를 통해 더 높은 성능을 달성한다는 점을 강조한다.",
        {},
    ),
    (
        11,
        "The modularity, versatility, and scalability",
        "심층 모델의 모듈성, 범용성, 확장성은 수많은 전용 수학적 방법론과 소프트웨어 개발 도구로 이어졌으며, 딥러닝을 독자적이고 방대한 기술 분야로 자리매김하게 했다.",
        {},
    ),
    (
        12,
        "1.1 Learning from data",
        "1.1 데이터로부터 학습하기",
        {},
    ),
    (
        12,
        "The simplest use case for a model trained from data",
        "데이터로부터 학습된 모델의 가장 단순한 활용 사례는 어떤 신호 <i>x</i>(예: 자동차 번호판 사진)가 주어졌을 때, 그로부터 어떤 양 <i>y</i>(예: 번호판에 적힌 문자열)를 예측하고자 하는 경우이다.",
        {"allow_replace": True},
    ),
    (
        12,
        "In many real-world situations where x is a high-dimensional",
        "<i>x</i>가 통제되지 않은 환경에서 포착된 고차원 신호인 많은 현실 상황에서는 <i>x</i>와 <i>y</i>를 연결하는 해석적 공식을 직접 만들어 내기가 지나치게 복잡하다.",
        {"allow_replace": True},
    ),
    (
        12,
        "What one can do is to collect a large",
        "이때 취할 수 있는 방법은 쌍 (<i>x</i><sub>n</sub>, <i>y</i><sub>n</sub>)으로 이루어진 대규모 <u>훈련 집합(training set)</u> <i>D</i>를 수집하고, <u>모수적 모델(parametric model)</u> <i>f</i>를 설계하는 것이다. 이는 동작을 조절하는 <u>학습 가능한 파라미터(trainable parameters)</u> <i>w</i>를 포함한 컴퓨터 코드이며, 적절한 값 <i>w</i><sup>*</sup>를 갖추면 훌륭한 예측기가 된다. 여기서 '훌륭하다'는 것은 어떤 <i>x</i>를 이 코드에 입력했을 때 계산되는 값 <i>ŷ</i> = <i>f</i>(<i>x</i>; <i>w</i><sup>*</sup>)가, 만약 <i>x</i>가 훈련 집합에 있었다면 짝지어졌을 <i>y</i>에 대한 좋은 추정치임을 뜻한다.",
        {"allow_replace": True},
    ),
    (
        12,
        "This notion of goodness is usually formalized",
        "이러한 적합도의 개념은 보통 <i>f</i>(·; <i>w</i>)가 <i>D</i>에서 뛰어날수록 작은 값을 갖는 <u>손실(loss)</u> <i>L</i>(<i>w</i>)로 정식화된다. 그러면 모델을 <u>훈련(training)</u>한다는 것은 <i>L</i>(<i>w</i><sup>*</sup>)를 최소화하는 값 <i>w</i><sup>*</sup>를 계산하는 과정을 뜻한다.",
        {"allow_replace": True},
    ),
    (
        13,
        "Most of the content of this book is about the definition",
        "이 책의 내용 대부분은 <i>f</i>의 정의에 관한 것이며, 현실적인 시나리오에서 <i>f</i>는 미리 정의된 하위 모듈들의 복잡한 결합으로 이루어진다.",
        {"allow_replace": True},
    ),
    (
        13,
        "The trainable parameters that compose w are often called",
        "<i>w</i>를 구성하는 학습 가능한 파라미터는 생물학적 신경망의 시냅스 가중치에 빗대어 종종 <u>가중치(weights)</u>라 불린다. 모델은 이러한 파라미터 외에도 <u>하이퍼파라미터(hyper-parameters)</u>에 의존하는 경우가 많으며, 이는 도메인 사전 지식, 모범 사례, 또는 자원 제약에 따라 설정된다. 하이퍼파라미터 역시 어떤 방식으로 최적화될 수 있지만, <i>w</i>를 최적화하는 기법과는 다른 방법이 사용된다.",
        {"allow_replace": True},
    ),
    (
        14,
        "1.2 Basis function regression",
        "1.2 기저 함수 회귀",
        {},
    ),
    (
        14,
        "We can illustrate the training of a model in a sim-",
        "<i>x</i><sub>n</sub>과 <i>y</i><sub>n</sub>이 두 실수이고 손실이 <u>평균 제곱 오차(mean squared error)</u>인 단순한 경우를 통해 모델의 훈련 과정을 살펴볼 수 있다:",
        {"allow_replace": True, "bbox": [7.72, 39.89, 220.29, 77.9]},
    ),
    (
        14,
        "is a linear combination of a predefined basis",
        "여기서 <i>f</i>(·; <i>w</i>)는 미리 정의된 기저 함수 <i>f</i><sub>1</sub>, …, <i>f</i><sub>K</sub>의 선형 결합이며, <i>w</i> = (<i>w</i><sub>1</sub>, …, <i>w</i><sub>K</sub>)이다:",
        {"allow_replace": True},
    ),
    (
        14,
        "is linear with respect to the wks",
        "<i>f</i>(<i>x</i><sub>n</sub>; <i>w</i>)는 <i>w</i><sub>k</sub>에 대해 선형이고 <i>L</i>(<i>w</i>)는 <i>f</i>(<i>x</i><sub>n</sub>; <i>w</i>)에 대해 이차 함수이므로,",
        {"allow_replace": True},
    ),
    (
        15,
        "is quadratic with respect to the wks",
        "손실 <i>L</i>(<i>w</i>)는 <i>w</i><sub>k</sub>에 대해 이차 함수이며, 이를 최소화하는 <i>w</i><sup>*</sup>를 찾는 문제는 선형 방정식계를 푸는 것으로 귀결된다. 가우시안 커널을 <i>f</i><sub>k</sub>로 사용한 예시는 그림 1.1을 참고하라.",
        {"allow_replace": True},
    ),
    (
        14,
        "Figure 1.1: Given a basis of functions",
        "그림 1.1: 기저 함수(파란 곡선)와 훈련 집합(검은 점)이 주어지면, 평균 제곱 오차 기준으로 훈련 집합을 근사하는 기저 함수의 최적 선형 결합(빨간 곡선)을 계산할 수 있다.",
        {},
    ),
    (
        16,
        "1.3 Under and overfitting",
        "1.3 과소적합과 과대적합",
        {},
    ),
    (
        16,
        "A key element is the interplay between",
        "핵심 요소는 모델의 <u>용량(capacity)</u>, 즉 다양한 데이터에 적합할 수 있는 유연성과 능력, 그리고 훈련 데이터의 양과 질 사이의 상호작용이다. 용량이 부족하면 모델이 데이터에 적합하지 못해 훈련 중 높은 오차가 발생한다. 이를 <u>과소적합(underfitting)</u>이라 한다.",
        {},
    ),
    (
        16,
        "On the contrary, when the amount of data is insufficient",
        "반대로 그림 1.2에서 보듯 데이터의 양이 부족하면 모델은 훈련 예제에만 특화된 성질을 학습하는 경향이 있어, 훈련 중에는 뛰어난 성능을 보이지만 그 대가로",
        {},
    ),
    (
        16,
        "Figure 1.2: If the amount of training data",
        "그림 1.2: 모델의 용량에 비해 훈련 데이터(검은 점)의 양이 적으면, 훈련 중 적합된 모델(빨간 곡선)의 경험적 성능은 데이터의 근본적",
        {},
    ),
    (
        16,
        "ing data structure (thin black curve)",
        "구조(가는 검은 곡선)에 대한 실제 적합도를 잘 반영하지 못하며, 결과적으로 예측 유용성도 떨어진다.",
        {},
    ),
    (
        17,
        "fit to the global structure of the data",
        "데이터의 전역 구조에 대한 적합도가 낮아지고 새로운 입력에 대해 저조한 성능을 보인다. 이러한 현상을 <u>과대적합(overfitting)</u>이라 한다.",
        {},
    ),
    (
        17,
        "So, a large part of the art of applied",
        "따라서 응용 <u>기계학습(machine learning)</u>의 핵심 기법 중 상당 부분은 지나치게 유연하지 않으면서도 데이터에 적합할 수 있는 모델을 설계하는 데 있다. 이는 모델에 적절한 <u>귀납 편향(inductive bias)</u>을 부여함으로써 이루어지며, 모델의 구조가 다루는 데이터의 근본 구조와 부합하도록 만드는 것을 뜻한다.",
        {},
    ),
    (
        17,
        "Even though this classical perspective is relevant",
        "이러한 고전적 관점은 적당한 크기의 심층 모델에서는 여전히 유효하지만, 학습 가능한 파라미터 수가 매우 많고 용량이 극도로 큰 대형 모델이 여전히 뛰어난 예측 성능을 보이는 현상 앞에서는 혼란스러워진다. 이 주제는 § 3.6과 § 3.7에서 다시 다룬다.",
        {},
    ),
    (
        18,
        "1.4 Categories of models",
        "1.4 모델의 범주",
        {},
    ),
    (
        18,
        "We can organize the use of",
        "<u>기계학습(machine learning)</u> 모델의 활용은 크게 세 가지 범주로 나눌 수 있다.",
        {},
    ),
    (
        18,
        "consists of predicting a continuous-valued vector",
        "• <u>회귀(regression)</u>는 입력 신호 <i>X</i>가 주어졌을 때 연속값 벡터 <i>y</i> ∈ ℝ<sup>K</sup>(예: 물체의 기하학적 위치)를 예측하는 작업이다. 이는 § 1.2에서 본 설정을 다차원으로 일반화한 것이다. 훈련 집합은 입력 신호와 <u>정답(ground-truth)</u> 값의 쌍으로 구성된다.",
        {"allow_replace": True},
    ),
    (
        18,
        "aims at predicting a value from a finite set",
        "• <u>분류(classification)</u>는 유한 집합 {1, …, <i>C</i>}에서 하나의 값(예: 이미지 <i>X</i>의 레이블 <i>Y</i>)을 예측하는 것을 목표로 한다. 회귀와 마찬가지로 훈련 집합은 입력 신호와 정답(여기서는 해당 집합의 레이블)의 쌍으로 구성된다. 이를 다루는 표준 방식은 각 후보 클래스마다 점수를 하나씩 예측해 정답 클래스가 최고 점수를 갖도록 하는 것이다.",
        {"allow_replace": True},
    ),
    (
        18,
        "has as its objective to model the probability density",
        "• <u>밀도 모델링(density modeling)</u>은 데이터 자체(예: 이미지)의 확률 밀도 함수 <i>μ</i><sub>X</sub>를 모델링하는 것을 목표로 한다. 이 경우 훈련 집합은 예측할 연관 값 없이 <i>x</i><sub>n</sub>만으로 구성되며, 학습된 모델은 확률 밀도 함수를 평가하거나 분포에서 샘플링하거나 둘 다 수행할 수 있어야 한다.",
        {"allow_replace": True},
    ),
    (
        19,
        "Both regression and classification are generally",
        "회귀와 분류는 모두 일반적으로 <u>지도 학습(supervised learning)</u>이라 불린다. 훈련 중 목표값으로 필요한 예측 대상 값을 사람 전문가 등이 직접 제공해야 하기 때문이다. 반대로 밀도 모델링은 연관된 정답을 별도로 만들 필요 없이 기존 데이터만 있으면 충분하므로 보통 <u>비지도 학습(unsupervised learning)</u>으로 본다.",
        {},
    ),
    (
        19,
        "These three categories are not disjoint",
        "이 세 범주는 서로 배타적이지 않다. 예를 들어 분류는 클래스 점수 회귀로, 이산 시퀀스 밀도 모델링은 반복 분류로 정식화할 수 있다. 또한 이 범주들이 모든 경우를 포괄하는 것도 아니다. 복합적인 양을 예측하거나 다중 클래스를 예측하거나, 특정 신호에 조건부인 밀도를 모델링해야 할 수도 있다.",
        {},
    ),
]


def main() -> int:
    path = Path("translations/ch01.json")
    records = json.loads(path.read_text(encoding="utf-8"))

    matched = 0
    for page, substr, target, extra in TRANSLATIONS:
        hits = [r for r in records if r["page"] == page and substr in r["source"]]
        if len(hits) != 1:
            raise RuntimeError(f"Expected 1 match for (page={page}, {substr!r}), got {len(hits)}")
        rec = hits[0]
        rec["target"] = target
        rec.update(extra)
        matched += 1

    path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {matched} entries in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
