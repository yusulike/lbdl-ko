#!/usr/bin/env python3
"""Populate Chapter 2 (pp. 20-24) translations into translations/ch02.json."""

from __future__ import annotations

import json
from pathlib import Path

TRANSLATIONS: list[tuple[int, str, str, dict]] = [
    (
        20,
        "Chapter 2 Efficient Computation",
        "2장 효율적인 연산",
        {},
    ),
    (
        20,
        "From an implementation standpoint",
        "구현 관점에서 딥러닝은 방대한 데이터에 대해 막대한 연산을 수행하는 일이다. <u>그래픽 처리 장치(GPU, Graphics Processing Units)</u>는 이러한 연산을 합리적인 가격의 하드웨어에서 실행할 수 있게 해 줌으로써 이 분야의 성공에 결정적인 역할을 했다.",
        {},
    ),
    (
        20,
        "The importance of their use",
        "GPU 활용의 중요성과 그에 따라 효율적으로 수행할 수 있는 연산에 가해지는 기술적 제약으로 인해, 이 분야의 연구는 새로운 방법론의 수학적 타당성과 구현 가능성 사이에서 끊임없이 균형을 맞춰야 한다.",
        {},
    ),
    (
        21,
        "2.1 GPUs, TPUs, and batches",
        "2.1 GPU, TPU와 배치",
        {},
    ),
    (
        21,
        "Graphics Processing Units were originally designed",
        "GPU는 원래 실시간 이미지 합성을 위해 설계되었으며, 이를 위해 필요한 고도 병렬 아키텍처가 우연히도 심층 모델에 매우 적합하다. AI 분야에서의 활용이 늘어나면서 GPU에는 전용 <u>텐서 코어(tensor cores)</u>가 탑재되었고, 구글의 <u>텐서 처리 장치(TPU, Tensor Processing Units)</u>와 같은 딥러닝 특화 칩도 개발되었다.",
        {},
    ),
    (
        21,
        "A GPU possesses several thousand parallel units",
        "GPU는 수천 개의 병렬 연산 장치와 자체 고속 메모리를 갖추고 있다. 보통 병목이 되는 요소는 연산 장치의 개수가 아니라 <u>메모리에 대한 읽기-쓰기 연산</u>이다. 가장 느린 구간은 CPU 메모리와 GPU 메모리 사이이므로 장치 간 데이터 복사는 피해야 한다. 나아가 GPU 내부 구조 자체도 더 작지만 더 빠른 여러 계층의 <u>캐시 메모리(cache memory)</u>로 이루어져 있으므로, 이러한 서로 다른 캐시 간의 복사를 피하도록 연산을 구성해야 한다.",
        {},
    ),
    (
        21,
        "This is achieved, in particular",
        "이는 특히 GPU 메모리에 통째로 들어가 병렬로 처리될 수 있는 <u>샘플 배치(batches of samples)</u> 단위로 연산을 구성함으로써 달성된다. 어떤 연산자가 샘플과 모델 파라미터를 결합할 때는 둘 다 실제 연산 장치 가까운 캐시 메모리로 옮겨야",
        {},
    ),
    (
        22,
        "units. Proceeding by batches allows",
        "한다. 배치 단위로 처리하면 샘플마다 모델 파라미터를 복사하는 대신 단 한 번만 복사하면 된다. 실제로 GPU는 메모리에 들어가는 배치 하나를 단일 샘플 하나와 거의 비슷한 속도로 처리한다.",
        {},
    ),
    (
        22,
        "A standard GPU has a theoretical",
        "표준 GPU의 이론적 <u>최대 성능(peak performance)</u>은 초당 10<sup>13</sup>–10<sup>14</sup>회의 부동소수점 연산(<u>FLOPs</u>)이며, 메모리 용량은 보통 8~80기가바이트 수준이다. 표준 FP32 부동소수점 인코딩은 32비트를 사용하지만, 실험 결과에 따르면 16비트 인코딩이나 일부 피연산자에 대해 그보다 적은 비트를 사용해도 성능이 저하되지 않는다.",
        {"allow_replace": True},
    ),
    (
        22,
        "We will come back in § 3.7",
        "심층 아키텍처의 거대한 규모에 대해서는 § 3.7에서 다시 다룬다.",
        {"bbox": [7.72, 211.1, 218.45, 235.56]},
    ),
    (
        22,
        "deep architectures.",
        "",
        {"allow_replace": False, "protected_reason": "merged_into_p22_b2"},
    ),
    (
        23,
        "2.2 Tensors",
        "2.2 텐서",
        {},
    ),
    (
        23,
        "such as PyTorch or JAX manipulate",
        "GPU와 PyTorch, JAX 같은 <u>딥러닝 프레임워크</u>는 처리할 양들을 여러 이산 축을 따라 배열된 스칼라의 모음인 <u>텐서(tensors)</u>로 구성해 다룬다. 텐서는 벡터와 행렬의 개념을 일반화한 ℝ<sup>N<sub>1</sub>×⋯×N<sub>D</sub></sup>의 원소이다.",
        {"allow_replace": True},
    ),
    (
        23,
        "Tensors are used to represent both",
        "텐서는 처리할 신호, 모델의 <u>학습 가능한 파라미터</u>, 그리고 모델이 계산하는 중간값들을 모두 표현하는 데 사용된다. 이 중 중간값은 뉴런의 활성화에 빗대어 <u>활성화(activations)</u>라 불린다.",
        {},
    ),
    (
        23,
        "For instance, a time series is naturally encoded",
        "예를 들어 시계열 데이터는 자연스럽게 <i>T</i> × <i>D</i> 텐서로, 혹은 역사적 이유로 <i>D</i> × <i>T</i> 텐서로 인코딩된다. 여기서 <i>T</i>는 지속 시간이고 <i>D</i>는 각 시점의 특징 표현 차원으로, 종종 <u>채널(channels)</u> 수라 불린다. 마찬가지로 2차원 구조의 신호는 <i>D</i> × <i>H</i> × <i>W</i> 텐서로 표현할 수 있으며, <i>H</i>와 <i>W</i>는 높이와 너비이다. RGB 이미지는 <i>D</i> = 3에 해당하지만, 대형 모델에서는 채널 수가 수천 개까지 늘어날 수 있다.",
        {"allow_replace": True},
    ),
    (
        23,
        "Adding more dimensions allows",
        "차원을 더 추가하면 여러 객체의 모음도 표현할 수 있다. 예를 들어 해상도가 32×24인 RGB 이미지 50장은 다음과 같이 인코딩할 수 있다:",
        {"allow_replace": True},
    ),
    (
        24,
        "a 50×3×24×32 tensor.",
        "50×3×24×32 텐서.",
        {"allow_replace": True},
    ),
    (
        24,
        "Deep learning libraries provide a large number",
        "딥러닝 라이브러리는 표준 선형대수, 복잡한 형태 변환과 추출, 그리고 4장에서 살펴볼 딥러닝 전용 연산에 이르기까지 방대한 연산을 제공한다. 텐서 구현은 형태(shape) 표현과 메모리 내 계수의 저장 배치를 분리하므로, 많은 형태 변환·전치·추출 연산을 계수 복사 없이 극도로 빠르게 수행할 수 있다.",
        {},
    ),
    (
        24,
        "In practice, virtually any computation",
        "실제로 거의 모든 연산은 기본 텐서 연산으로 분해할 수 있으며, 이를 통해 언어 수준의 비병렬 반복문과 비효율적인 메모리 관리를 피할 수 있다.",
        {},
    ),
    (
        24,
        "Besides being convenient tools",
        "텐서는 편리한 도구일 뿐만 아니라 연산 효율성을 달성하는 데 핵심적인 역할을 한다. 드라이버, 라이브러리, 모델 설계자부터 컴퓨터와 칩 설계자에 이르기까지, 실제 동작하는 심층 모델 개발에 참여하는 모든 이가 데이터가 텐서 형태로 다루어진다는 사실을 알고 있다. 그 결과로 생기는 지역성과 블록 분해 가능성 제약 덕분에 이 사슬의 모든 참여자가 최적의 설계를 이끌어 낼 수 있다.",
        {},
    ),
]


def main() -> int:
    path = Path("translations/ch02.json")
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
