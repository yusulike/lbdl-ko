#!/usr/bin/env python3
"""Populate Chapter 3 Part 3 (pp. 48-58) translations into translations/ch03.json."""

from __future__ import annotations

import json
from pathlib import Path

TRANSLATIONS: list[tuple[int, str, str, dict]] = [
    (48, "3.6 Training protocols", "3.6 훈련 프로토콜", {}),
    (
        48,
        "Training a deep network requires defining a protocol",
        "심층 신경망을 훈련하려면 연산과 데이터를 최대한 활용하고 새로운 데이터에서도 좋은 성능을 보장할 수 있는 프로토콜을 정의해야 한다.",
        {},
    ),
    (
        48,
        "As we saw in § 1.3, the performance on the training",
        "§ 1.3에서 보았듯이 훈련 샘플에서의 성능은 오해를 부를 수 있으므로, 가장 단순한 설정에서도 최소 두 개의 샘플 집합이 필요하다. 하나는 모델 파라미터를 최적화하는 데 쓰는 <u>훈련 집합(training set)</u>이고, 다른 하나는 훈련된 모델의 성능을 평가하는 <u>테스트 집합(test set)</u>이다.",
        {},
    ),
    (
        48,
        "Additionally, there are usually",
        "여기에 더해 보통 모델 아키텍처, 학습률, 손실 함수의 정규화 항과 관련된 <u>하이퍼파라미터</u>도 조정해야 한다. 이 경우 최적의 구성을 평가하기 위해 훈련 집합과 테스트 집합 모두와 겹치지 않는 <u>검증 집합(validation set)</u>이 필요하다.",
        {},
    ),
    (
        48,
        "The full training is usually decomposed into",
        "전체 훈련은 대개 <u>에폭(epochs)</u>으로 나뉘며, 각 에폭은 모든 훈련 예제를 한 번씩 훑는 것에 해당한다. 손실의 일반적인 변화 양상은 최적화가 진행되는 동안 훈련 손실은 계속 감소하는 반면, 검증 손실은 일정 에폭 이후 최솟값에 도달했다가 다시 증가하기 시작하며, 이는 § 1.3에서 소개하고",
        {},
    ),
    (49, "Number of epochs", "에폭 수", {"align": "center"}),
    (49, "Overfitting", "과대적합", {"align": "center"}),
    (
        49,
        "Figure 3.5: As training progresses",
        "그림 3.5: 훈련이 진행됨에 따라 모델의 성능은 보통 손실을 통해 모니터링된다. 훈련 손실은 최적화 과정을 이끌며 계속 감소하는 반면, 검증 손실은 모델의 과대적합을 평가하기 위해 별도의 예제 집합에서 추정된다. 모델이 주어진 훈련 집합 특유의 무작위 구조를 반영하기 시작하면 과대적합이 나타나며 검증 손실이 증가하기 시작한다.",
        {},
    ),
    (
        49,
        "introduced in § 1.3 and illustrated in Figure 3.5.",
        "그림 3.5에 나타난 <u>과대적합(overfitting)</u> 구간을 반영한다.",
        {},
    ),
    (
        49,
        "Paradoxically, although they should suffer",
        "역설적이게도 대형 모델은 큰 용량 때문에 심각한 과대적합을 겪어야 할 것 같지만, 훈련이 진행될수록 보통 성능이 계속 향상된다. 이는 훈련 집합에서의 성능이 거의 완벽해진 이후에는 모델의 <u>귀납 편향(inductive bias)</u>이 최적화의 주된 동인이 되기 때문일 수 있다",
        {},
    ),
    (
        50,
        "on the training set [Belkin et al., 2018].",
        "[Belkin et al., 2018].",
        {},
    ),
    (
        50,
        "An important design choice is the",
        "중요한 설계 선택 중 하나는 훈련 중의 <u>학습률 스케줄(learning rate schedule)</u>, 즉 경사 하강법의 각 반복에서 사용할 <u>학습률</u> 값을 지정하는 것이다. 일반적인 방침은 최적화가 초반에 나쁜 국소 최솟값에 갇히지 않도록 초기 학습률을 크게 두고, 이후에는 최적화된 파라미터 값이 튕기지 않고 손실 지형의 좁은 골짜기에 있는 좋은 최솟값에 도달하도록 점차 줄이는 것이다.",
        {},
    ),
    (
        50,
        "The training of very large models may take months",
        "초대형 모델의 훈련은 수천 개의 고성능 GPU에서 몇 달이 걸릴 수 있으며 수백만 달러의 비용이 든다. 이 규모에서는 특히 손실 변화 양상을 바탕으로 많은 수동 개입이 이루어지기도 한다.",
        {},
    ),
    (50, "Fine-tuning", "미세 조정", {"allow_replace": True}),
    (
        50,
        "It is often beneficial to adapt an already trained",
        "이미 훈련된 모델을 <u>다운스트림 과제(downstream task)</u>라 불리는 새로운 과제에 적응시키는 것이 유익한 경우가 많다.",
        {},
    ),
    (
        50,
        "It can be because the amount of data for the original",
        "원래 과제의 데이터는 풍부하지만 다운스트림 과제의 데이터는 제한적이고, 두 과제가 충분히 유사하여 첫 번째 과제에서 학습한 통계적 구조가",
        {},
    ),
    (
        51,
        "learned for the first provide a good inductive bias",
        "두 번째 과제에 좋은 귀납 편향을 제공하기 때문일 수 있다. 또한 기존 모델에 인코딩된 패턴을 재사용해 훈련 비용을 줄이기 위해서일 수도 있다.",
        {},
    ),
    (
        51,
        "to a specific task is achieved with",
        "<u>사전 훈련 모델(pre-trained model)</u>을 특정 과제에 적응시키는 것은 <u>미세 조정(fine-tuning)</u>으로 이루어지며, 이는 무작위 초기화 대신 사전 훈련 모델에서 시작한다는 점만 빼면 다운스트림 과제에 대한 표준 훈련 절차와 같다.",
        {},
    ),
    (
        51,
        "This is the main strategy for most computer vision",
        "이는 ImageNet [Deng et al., 2009] 분류로 사전 훈련된 모델을 주로 사용하는 대부분의 컴퓨터 비전 응용에서 핵심 전략이며(§ 6.3, § 6.4 참고), 순수 생성형 사전 훈련 <u>대규모 언어 모델(Large Language Models)</u>을 대화형 어시스턴트 모델로 재활용하는 방식이기도 하다(§ 7.1 참고).",
        {},
    ),
    (
        51,
        "We come back to techniques to cope with lim-",
        "추론과 미세 조정에서 제한된 자원에 대응하는 기법은 8장에서 다시 다룬다.",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (52, "3.7 The benefits of scale", "3.7 규모의 이점", {}),
    (
        52,
        "There is an accumulation of empirical results",
        "모델 크기를 이에 맞춰 함께 키우기만 하면 테스트 데이터 손실 등으로 평가한 성능이 데이터 양에 따라 놀라운 <u>스케일링 법칙(scaling laws)</u>을 따르며 향상된다는 경험적 결과가 축적되고 있다 [Kaplan et al., 2020] (그림 3.6 참고).",
        {},
    ),
    (
        52,
        "Benefiting from these scaling laws in the multibillion",
        "수십억 샘플 영역에서 이러한 스케일링 법칙의 혜택을 누릴 수 있는 것은 부분적으로 계층 수나 특징 차원을 늘려 임의로 확장할 수 있는 심층 모델의 구조 덕분이다. 또한 이러한 모델이 구현하는 연산의 분산적 성격과, 한 번에 데이터의 일부만 필요로 하여 연산 장치 메모리보다 훨씬 큰 데이터셋에서도 동작할 수 있는 <u>확률적 경사 하강법</u> 덕분이기도 하다. 그 결과 그림 3.7에서 보듯 모델의 기하급수적 성장이 일어났다.",
        {},
    ),
    (
        52,
        "Typical vision models have 10–100 million",
        "일반적인 비전 모델은 1천만~1억 개의 <u>학습 가능한 파라미터</u>를 가지며 훈련에 10<sup>18</sup>–10<sup>19</sup> FLOPs가 필요하다 [He et al., 2015; Sevilla et al., 2022]. 언어 모델은 1억 개에서 수천억",
        {"allow_replace": True},
    ),
    (53, "Test loss Test loss Test loss", "", {"allow_replace": False}),
    (53, "Compute (peta-FLOP/s-day)", "연산량 (peta-FLOP/s-day)", {"align": "center"}),
    (53, "Dataset size (tokens)", "데이터셋 크기 (토큰)", {"align": "center"}),
    (53, "Number of parameters", "파라미터 수", {"align": "center"}),
    (
        53,
        "Figure 3.6: Test loss of a language model",
        "그림 3.6: 언어 모델의 테스트 손실을 연산량(petaflop/s-day), 데이터셋 크기(단어 조각인 토큰 수), 모델 크기(파라미터 수)에 따라 나타낸 그래프 [Kaplan et al., 2020].",
        {},
    ),
    (54, "ImageNet 2012 1.2M 150Gb", "", {"allow_replace": False}),
    (54, "WMT-18-de-en 2018 14M 8Gb", "", {"allow_replace": False}),
    (
        54,
        "Table 3.1: Some examples of publicly available datasets.",
        "표 3.1: 공개 데이터셋의 예시. 도서 권수 환산치는 1권당 250쪽, 쪽당 2,000자 기준의 대략적 추정치이다.",
        {},
    ),
    (
        54,
        "dreds of billions of trainable parameters",
        "개의 학습 가능한 파라미터를 가지며 훈련에 10<sup>20</sup>–10<sup>23</sup> FLOPs가 필요하다 [Devlin et al., 2018; Brown et al., 2020; Chowdhery et al., 2022; Sevilla et al., 2022]. 이러한 모델은 고성능 GPU가 여러 장 탑재된 머신을 필요로 한다.",
        {"allow_replace": True},
    ),
    (
        54,
        "Training these large models is impossible using",
        "이러한 대형 모델은 제작 비용이 높고 규모가 제한적인 상세 정답 데이터셋으로는 훈련할 수 없다. 대신 인터넷에서 구할 수 있는 데이터를 최소한의 정제만 거쳐(또는 거의 거치지 않고) 자동으로 결합한 데이터셋으로 훈련한다. 이러한 집합은 웹페이지의 텍스트와 이미지, 동영상의 소리와 이미지 등 여러 모달리티를 결합해 대규모 지도 학습에 활용될 수 있다.",
        {},
    ),
    (55, "Transformer", "", {"allow_replace": False}),
    (55, "Training cost (FLOP)", "", {"allow_replace": False}),
    (
        55,
        "Figure 3.7: Training costs in number of FLOP",
        "그림 3.7: 주요 이정표 모델의 훈련 비용(FLOP 수) [Sevilla et al., 2023]. 색상은 응용 분야를 나타낸다: 컴퓨터 비전(파란색), 자연어 처리(빨간색), 기타(검은색). 점선은 A100 SXM 16비트 정밀도 기준 에너지 소비량에 해당한다. 참고로 2021년 미국 전체 전력 소비량은 3920TWh였다.",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (
        56,
        "As of 2024, the most powerful models",
        "2024년 현재 가장 강력한 모델은 초대규모 텍스트 데이터셋(표 3.1 참고)으로 훈련된 이른바 <u>대규모 언어 모델(LLM, Large Language Models)</u>이며, § 5.3과 § 7.1에서 자세히 다룬다.",
        {},
    ),
    (57, "3.8 Large-Scale Parallel Training", "3.8 대규모 병렬 훈련", {}),
    (
        57,
        "Training very large models requires amounts of memory",
        "초대형 모델을 훈련하려면 단일 GPU가 제공할 수 있는 수준을 넘어서는 메모리와 연산량이 필요하다. 따라서 작업을 여러 장치에 분산해야 하며, 이를 위한 여러 전략이 개발되었다.",
        {},
    ),
    (
        57,
        "The simplest strategy is",
        "가장 단순한 전략은 <u>분산 데이터 병렬화(DDP, Distributed Data Parallelism)</u>이다. 모델 전체를 각 GPU에 복제하고, 각 복제본이 샘플 <u>배치</u>의 서로 다른 부분을 처리한다. 역전파 중 각 GPU는 자신이 계산한 기울기를 다른 모든 GPU와 통신하여 모든 복제본이 동일하게 갱신되고 동기화를 유지하도록 한다. 데이터 병렬화는 유효 배치 크기를 장치 수에 비례해 선형적으로 늘려 주지만, 전체 모델이 모든 장치의 메모리에 들어가야 한다는 제약이 있다.",
        {},
    ),
    (
        57,
        "When the model becomes too large to fit on a sin-",
        "모델이 너무 커져 단일 GPU에 들어가지 못할 때, <u>완전 샤딩 데이터 병렬화(FSDP, Fully Sharded Data Parallelism)</u>는 학습 가능한 파라미터를 여러 장치에 분산함으로써 데이터 병렬화의 확장성과 메모리 절약을 결합한다 [Zhao et al., 2023]. 각 장치는 <u>샤드(shards)</u>라 불리는 파라미터·기울기·옵티마이저 상태의 조각만 저장한다. 연산에 파라미터 텐서가 필요해지면 모든 샤드를 일시적으로",
        {"allow_replace": True, "merge_next_count": 1},
    ),
    (
        58,
        "gathered, used, and then released.",
        "모아 사용한 뒤 해제한다. 이를 통해 최대 모델 크기가 장치 수에 비례해 선형적으로 증가하지만, GPU 간 통신량이 늘어나며 이는 연산과 중첩해 숨길 수 있다.",
        {},
    ),
    (
        58,
        "An alternative to FSDP is pipeline",
        "FSDP의 대안은 <u>파이프라인 병렬화(pipeline parallelism)</u>로, 전체 <u>계층</u>을 서로 다른 GPU에 배치해 파라미터 통신을 활성화 통신으로 맞바꾸는 방식이다.",
        {},
    ),
    (
        58,
        "For very large models, when individual layers",
        "개별 계층조차 단일 장치에 다 들어가지 않는 초대형 모델에서는 <u>텐서 병렬화(tensor parallelism)</u>가 행렬 곱의 성질을 이용해 행렬 곱을 블록 곱으로 분해하고, 그 중간 결과를 간단한 연산으로 합쳐 전체 행렬 곱을 얻는다.",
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
        if len(hits) > 1:
            exact = [(idx, r) for idx, r in hits if r["source"] == substr]
            if len(exact) == 1:
                hits = exact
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
    print(f"Updated {matched} entries (pp. 48-58) in {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
