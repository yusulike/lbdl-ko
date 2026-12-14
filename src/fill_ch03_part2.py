#!/usr/bin/env python3
"""Populate Chapter 3 Part 2 (pp. 37-47) translations into translations/ch03.json."""

from __future__ import annotations

import json
from pathlib import Path

TRANSLATIONS: list[tuple[int, str, str, dict]] = [
    (
        37,
        "bounce around a good minimum and never descend",
        "좋은 최솟값 주변을 맴돌기만 할 뿐 내려가지 못할 수 있다. § 3.6에서 살펴보겠지만 학습률은 반복 횟수 <i>n</i>에 따라 달라질 수 있다.",
        {"allow_replace": True},
    ),
    (37, "Stochastic Gradient Descent", "확률적 경사 하강법", {"allow_replace": True}),
    (
        37,
        "All the losses used in practice can be expressed",
        "실제로 사용되는 모든 손실 함수는 작은 샘플 그룹별 손실이나 다음과 같은 샘플별 손실의 평균으로 표현할 수 있다:",
        {},
    ),
    (
        37,
        "for some L, and the gradient is then:",
        "여기서 어떤 <i>L</i>에 대해 <i>ℓ</i><sub>n</sub>(<i>w</i>) = <i>L</i>(<i>f</i>(<i>x</i><sub>n</sub>; <i>w</i>), <i>y</i><sub>n</sub>)이며, 기울기는 다음과 같다:",
        {"allow_replace": True},
    ),
    (
        37,
        "would compute exactly the sum in Equation 3.2",
        "이에 따른 <u>경사 하강법(gradient descent)</u>은 보통 연산량이 매우 큰 식 3.2의 합을 정확히 계산한 뒤 식 3.1에 따라 파라미터를 갱신한다. 그러나 샘플이 적절히 섞여 있는 등 합리적인 교환 가능성 가정 아래에서는, 식 3.2의 임의의 부분합도 잡음은 있지만 전체 합의 불편 추정량이다. 따라서 부분합으로 파라미터를 갱신하는 것은",
        {},
    ),
    (
        38,
        "for the same computational budget, with noisier",
        "동일한 연산 예산으로 잡음이 더 큰 기울기 추정치를 사용해 더 많은 기울기 단계를 수행하는 것에 해당한다. 데이터의 중복성 덕분에 이는 훨씬 더 효율적인 전략이 된다.",
        {},
    ),
    (
        38,
        "We saw in § 2.1 that processing a batch of sam-",
        "§ 2.1에서 보았듯이 연산 장치의 메모리에 들어갈 만큼 작은 샘플 배치를 처리하는 속도는 대개 단일 샘플 하나를 처리하는 속도와 비슷하다. 따라서 표준 접근법은 전체 집합 <i>D</i>를 <u>배치(batches)</u>로 나누고, 각 배치에서 계산한 기울기 추정치로 파라미터를 갱신하는 것이다. 이를 미니배치 확률적 경사 하강법, 줄여서 <u>확률적 경사 하강법(SGD)</u>이라 한다.",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (
        38,
        "It is important to note that this process is extremely",
        "이 과정은 극도로 점진적이며, 미니배치 수와 기울기 단계 수가 보통 수백만 회에 달한다는 점을 유념해야 한다.",
        {},
    ),
    (
        38,
        "As with many algorithms, intuition breaks down",
        "많은 알고리즘이 그렇듯 고차원에서는 직관이 통하지 않는다. 이 절차가 국소 최솟값에 쉽게 갇힐 것처럼 보일 수 있지만, 실제로는 파라미터 수, 모델 설계, 데이터의 확률성 덕분에 예상보다 훨씬 높은 효율을 보인다.",
        {},
    ),
    (
        38,
        "Plenty of variations of this standard strategy",
        "이 표준 전략에 대해서는 수많은 변형이 제안되었다. 그중 가장 널리 쓰이는 것은",
        {},
    ),
    (
        39,
        "Adam [Kingma and Ba, 2014]",
        "Adam [Kingma and Ba, 2014]으로, 기울기 각 성분의 평균과 분산의 이동 추정치를 유지하며 자동으로 정규화함으로써 스케일 문제와 모델 각 부위의 학습 속도 차이를 방지한다.",
        {},
    ),
    (40, "3.4 Backpropagation", "3.4 역전파", {}),
    (
        40,
        "requires a technical means to compute",
        "<u>경사 하강법</u>을 사용하려면 <i>ℓ</i> = <i>L</i>(<i>f</i>(<i>x</i>; <i>w</i>); <i>y</i>)에 대해 ∇<i>ℓ</i>|<sub>w</sub>(<i>w</i>)를 계산할 기술적 수단이 필요하다. <i>f</i>와 <i>L</i>이 모두 표준 텐서 연산의 합성이므로, 여느 수학식과 마찬가지로 미분학의 <u>연쇄 법칙(chain rule)</u>을 통해 그 표현식을 얻을 수 있다.",
        {"allow_replace": True},
    ),
    (
        40,
        "For the sake of making notation lighter",
        "표기를 간결하게 하기 위해, 문맥상 명확하므로 기울기가 어느 지점에서 계산되는지는 생략한다.",
        {},
    ),
    (
        40,
        "Figure 3.3: Given a model",
        "그림 3.3: 모델 <i>f</i> = <i>f</i><sup>(D)</sup> ∘ ⋯ ∘ <i>f</i><sup>(1)</sup>가 주어지면, 순전파는 <i>f</i><sup>(d)</sup>의 출력 <i>x</i><sup>(d)</sup>를 순서대로 계산한다(위, 검은색). 역전파는 야코비안을 곱해 활성화 <i>x</i><sup>(d−1)</sup>(아래, 파란색)와 파라미터 <i>w</i><sub>d</sub>(아래, 빨간색)에 대한 손실의 기울기를 거꾸로 계산한다.",
        {"allow_replace": True, "merge_next_count": 3},
    ),
    (41, "Forward and backward passes", "순전파와 역전파", {"allow_replace": True}),
    (
        41,
        "Consider the simple case of a composition of mappings:",
        "사상들이 합성된 단순한 경우를 생각해 보자:",
        {},
    ),
    (
        41,
        "can be computed by starting with",
        "<i>f</i>(<i>x</i>; <i>w</i>)의 출력은 <i>x</i><sup>(0)</sup> = <i>x</i>에서 시작해 다음을 반복 적용하여 계산할 수 있으며,",
        {"allow_replace": True},
    ),
    (
        41,
        "as the final value.",
        "최종값은 <i>x</i><sup>(D)</sup>이다.",
        {"allow_replace": True},
    ),
    (
        41,
        "The individual scalar values of these intermediate",
        "이 중간 결과 <i>x</i><sup>(d)</sup>의 개별 스칼라 값은 전통적으로 뉴런의 활성화에 빗대어 <u>활성화(activations)</u>라 불리며, <i>D</i>는 모델의 깊이, 개별 사상 <i>f</i><sup>(d)</sup>는 § 4.1에서 보게 될 <u>계층(layers)</u>, 그리고 이들의 순차적 계산을 <u>순전파(forward pass)</u>라 한다(그림 3.3 위쪽 참고).",
        {"allow_replace": True},
    ),
    (
        41,
        "Conversely, the gradient",
        "반대로 <i>f</i><sup>(d−1)</sup>의 출력 <i>x</i><sup>(d−1)</sup>에 대한 손실의 기울기 ∇<i>ℓ</i>|<sub>x<sup>(d−1)</sup></sub>는 <i>f</i><sup>(d)</sup>의 출력에 대한 기울기 ∇<i>ℓ</i>|<sub>x<sup>(d)</sup></sub>에 변수 <i>x</i>에 대한 <i>f</i><sup>(d)</sup>의 야코비안 <i>J</i><sub>f<sup>(d)</sup>|x</sub>를 곱한 값이다. 따라서 모든 <i>f</i><sup>(d)</sup> 출력에 대한 기울기는 ∇<i>ℓ</i>|<sub>x<sup>(D)</sup></sub> = ∇<i>L</i>|<sub>x</sub>에서 시작해 역방향으로 재귀 계산할 수 있다.",
        {"allow_replace": True},
    ),
    (
        42,
        "And the gradient that we are interested in for training",
        "그리고 훈련에서 우리가 구하고자 하는 기울기인 ∇<i>ℓ</i>|<sub>w<sub>d</sub></sub>는 <i>f</i><sup>(d)</sup>의 출력에 대한 기울기에 파라미터에 대한 <i>f</i><sup>(d)</sup>의 야코비안 <i>J</i><sub>f<sup>(d)</sup>|w</sub>를 곱한 값이다.",
        {"allow_replace": True},
    ),
    (
        42,
        "This iterative computation of the gradients with respect",
        "중간 활성화에 대한 기울기와 각 계층의 파라미터에 대한 기울기를 이렇게 반복적으로 계산하는 과정을 <u>역전파 패스(backward pass)</u>라 한다(그림 3.3 아래쪽 참고). 이 계산과 경사 하강법 절차를 결합한 것을 <u>역전파(backpropagation)</u>라 부른다.",
        {},
    ),
    (
        42,
        "In practice, the implementation details of the forward",
        "실제로 순전파와 역전파의 구현 세부 사항은 프로그래머에게 감추어져 있다. 딥러닝 프레임워크는 기울기를 계산하는 연산 시퀀스를 자동으로 구성해 준다.",
        {},
    ),
    (
        42,
        "A particularly convenient algorithm is",
        "특히 편리한 알고리즘은 <u>Autograd</u> [Baydin et al., 2015]로, 텐서 연산을 추적해 기울기 계산용 연산자 조합을 즉석에서 구성한다. 덕분에 텐서를 다루는 명령형 프로그램만으로 어떤 양의 다른 양에 대한 기울기든 자동으로 계산할 수 있다.",
        {},
    ),
    (43, "Resource usage", "자원 사용량", {"allow_replace": True}),
    (
        43,
        "as we will see, the bulk of the computation",
        "<u>연산 비용(computational cost)</u> 측면에서 보자면, 연산의 대부분은 선형 연산에 쓰이며 각 선형 연산은 순전파에 행렬 곱 1회, 역전파의 야코비안 곱에 2회가 필요하므로 역전파는 순전파보다 대략 2배 더 비용이 든다.",
        {},
    ),
    (
        43,
        "during inference is roughly equal to that",
        "추론 시의 <u>메모리 요구량(memory requirement)</u>은 가장 메모리를 많이 쓰는 단일 계층의 요구량과 대략 같다. 반면 훈련 시에는 역전파에서 야코비안을 계산하기 위해 순전파 중 계산한 활성화를 보관해야 하므로 메모리 사용량이 모델의 깊이에 비례해 증가한다. <u>가역 계층(reversible layers)</u> [Gomez et al., 2017]을 사용하거나, 일부 계층의 활성화만 저장하고 나머지는 역전파 중 부분 순전파로 즉석에서 재계산하는 <u>체크포인팅(checkpointing)</u> [Chen et al., 2016]을 통해 메모리와 연산량을 맞바꾸는 기법도 존재한다.",
        {},
    ),
    (43, "Vanishing gradient", "기울기 소실", {"allow_replace": True}),
    (
        43,
        "A key historical issue when training a large network",
        "대규모 신경망을 훈련할 때 역사적으로 핵심이 된 문제는 기울기가 연산자를 거쳐 역방향으로 전파될 때 어떤 곱셈 인자로 스케일링되어,",
        {},
    ),
    (
        44,
        "multiplicative factor, and consequently decrease",
        "많은 계층을 통과하면서 기하급수적으로 감소하거나 증가할 수 있다는 점이다. 기울기 폭주를 막는 표준 방법은 기울기 노름이 고정 임곗값을 넘으면 해당 임곗값으로 재조정하는 <u>기울기 노름 클리핑(gradient norm clipping)</u> [Pascanu et al., 2013]이다.",
        {},
    ),
    (
        44,
        "When the gradient decreases exponentially, this",
        "기울기가 기하급수적으로 감소하는 현상을 <u>기울기 소실(vanishing gradient)</u>이라 하며, 이는 훈련을 불가능하게 만들거나 약한 형태라도 모델 각 부위가 서로 다른 속도로 갱신되게 하여 상호 적응을 해친다 [Glorot and Bengio, 2010].",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (
        44,
        "As we will see in Chapter 4, multiple techniques",
        "4장에서 살펴보겠지만 이를 방지하기 위한 다양한 기법이 개발되었으며, 이는 딥러닝 성공에 결정적이었던 관점의 전환을 반영한다. 즉, 범용 최적화 기법을 개선하려 하기보다 모델 자체를 최적화하기 쉽게 설계하는 방향으로 노력이 이동했다.",
        {},
    ),
    (45, "3.5 The value of depth", "3.5 깊이의 가치", {}),
    (
        45,
        "As the term “deep learning” indicates",
        "'딥러닝'이라는 용어가 시사하듯 유용한 모델은 대개 긴 사상 열의 합성이다. 이러한 모델을 <u>경사 하강법</u>으로 훈련하면, 그 절차가 점진적이고 국소적임에도 불구하고 사상들 사이에 정교한 상호 적응이 일어난다.",
        {},
    ),
    (
        45,
        "We can illustrate this behavior with a simple",
        "입력에 2×2 행렬을 곱하고 성분별로 Tanh를 적용하는 8개 계층과 최종 선형 분류기를 결합한 단순한 모델 ℝ<sup>2</sup> → ℝ<sup>2</sup>로 이 동작을 살펴볼 수 있다. 이는 § 5.1에서 볼 표준 <u>다층 퍼셉트론(Multi-Layer Perceptron)</u>의 단순화 버전이다.",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (
        45,
        "If we train this model with",
        "이 모델을 <u>SGD</u>와 <u>교차 엔트로피</u>로 간단한 이진 분류 과제(그림 3.4 왼쪽 위)에 훈련시키면, 행렬들이 상호 적응해 분류가 정확해질 때까지 공간을 변형하며, 이는 최종 아핀 연산 직전에 데이터가 선형 분리 가능해졌음을 뜻한다(그림 3.4 오른쪽 아래).",
        {},
    ),
    (
        45,
        "Such an example gives a glimpse of what a deep",
        "이러한 예시는 심층 모델이 무엇을 해낼 수 있는지 엿보게 해 주지만, 처리할 신호와 내부 표현이 모두 저차원이라는 점에서 부분적으로 오해를 부를 수 있다. 여기서는 모두 2차원으로 유지했는데 이는",
        {},
    ),
    (
        46,
        "Figure 3.4: Each plot shows the deformation",
        "그림 3.4: 각 그래프는 모델 입력 자체(왼쪽 위)에서 시작해 <i>d</i>개 계층을 거친 뒤 ℝ<sup>2</sup>에서 공간이 변형되고 훈련 점들이 재배치된 모습을 보여 준다. 마지막 그래프(오른쪽 아래)의 사선은 최종 아핀 결정 경계를 나타낸다.",
        {"allow_replace": True},
    ),
    (
        47,
        "visualization, while real models take advantage",
        "시각화를 위한 것이며, 실제 모델은 고차원 표현을 활용한다. 특히 고차원 표현은 많은 자유도를 제공해 최적화를 용이하게 한다.",
        {},
    ),
    (
        47,
        "Empirical evidence accumulated over twenty years",
        "20년에 걸쳐 축적된 경험적 증거는 다양한 응용 분야에서 최고 수준의 성능을 내려면 <u>잔차 신경망(residual networks)</u>(§ 5.2 참고)이나 <u>트랜스포머(Transformers)</u>(§ 5.3 참고)처럼 수십 개 계층을 가진 모델이 필수적임을 보여 준다.",
        {},
    ),
    (
        47,
        "Theoretical results show that, for a fixed",
        "이론적 결과 역시 고정된 연산 예산이나 파라미터 수에서 깊이를 늘리면 결과 사상의 복잡도가 더 커짐을 보여 준다 [Telgarsky, 2016].",
        {},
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
        merge_count = int(extra_copy.pop("merge_next_count", 0))
        if merge_count > 0:
            b = list(rec["bbox"])
            for offset in range(1, merge_count + 1):
                nxt = records[idx + offset]
                nb = nxt["bbox"]
                b = [
                    round(min(b[0], nb[0]), 2),
                    round(min(b[1], nb[1]), 2),
                    round(max(b[2], nb[2]), 2),
                    round(max(b[3], nb[3]), 2),
                ]
                nxt["allow_replace"] = False
                nxt["target"] = ""
            rec["bbox"] = b
        rec.update(extra_copy)
        matched += 1

    path.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {matched} entries (pp. 37-47) in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
