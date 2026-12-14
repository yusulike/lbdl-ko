#!/usr/bin/env python3
"""Populate Korean translations for Chapter 4 Part 4 (pp. 91-100)."""

from __future__ import annotations

import json
from pathlib import Path

KEEP_ORIGINAL: set[str] = {
    "p91-b3",  # diagram dual-column label
}

TRANSLATIONS: dict[str, str] = {
    "p91-b4": (
        "그림 4.11: 어텐션 연산자는 각 쿼리 <i>Q</i><sub><i>q</i></sub>를 모든 키 <i>K</i><sub>1</sub>, ..., <i>K</i><sub><i>N</i><sub><i>KV</i></sub></sub>와 "
        "비교해 정규화된 어텐션 점수 <i>A</i><sub><i>q</i>,1</sub>, ..., <i>A</i><sub><i>q</i>,<i>N</i><sub><i>KV</i></sub></sub>를 구한 뒤(왼쪽 및 식 4.1), "
        "이 점수로 값 <i>V</i><sub>1</sub>, ..., <i>V</i><sub><i>N</i><sub><i>KV</i></sub></sub>를 가중 평균해 결과 <i>Y</i><sub><i>q</i></sub>를 계산하는 것으로 해석할 수 있다(오른쪽 및 식 4.2)."
    ),
    "p91-b5": (
        "<u>대규모 언어 모델(Large Language Model)</u>의 지배적 아키텍처인 <u>트랜스포머(Transformer)</u>의 핵심 구성 요소다. "
        "§ 5.3 및 § 7.1 참조."
    ),
    "p91-b6": "어텐션 연산자",
    "p91-b8": (
        "• 크기가 <i>N</i><sub><i>Q</i></sub> × <i>D</i><sub><i>QK</i></sub>인 <u>쿼리(query)</u> 텐서 <i>Q</i>,<br>"
        "• 크기가 <i>N</i><sub><i>KV</i></sub> × <i>D</i><sub><i>QK</i></sub>인 <u>키(key)</u> 텐서 <i>K</i>,<br>"
        "• 크기가 <i>N</i><sub><i>KV</i></sub> × <i>D</i><sub><i>V</i></sub>인 <u>값(value)</u> 텐서 <i>V</i>가 주어지면,"
    ),
    "p91-b9": "<u>어텐션 연산자</u>는 다음 텐서를 계산한다:",
    "p91-b11": (
        "그 차원은 <i>N</i><sub><i>Q</i></sub> × <i>D</i><sub><i>V</i></sub>이다. 이를 위해 먼저 모든 쿼리 인덱스 <i>q</i>와 모든 키 인덱스"
    ),
    "p92-b0": (
        "<i>k</i>에 대해 쿼리 <i>Q</i><sub><i>q</i></sub>와 키들의 내적에 대한 <u>소프트아그맥스(softargmax)</u>로 어텐션 점수 <i>A</i><sub><i>q</i>,<i>k</i></sub>를 계산한다:"
    ),
    "p92-b14": "<i>D</i><sub><i>QK</i></sub>가 커져도 값의 범위를 대략 일정하게 유지해 준다.",
    "p92-b15": (
        "이어서 각 쿼리에 대해 어텐션 점수에 따라 값들을 가중 평균함으로써 검색된 값을 계산한다(그림 4.11 참조):"
    ),
    "p92-b20": (
        "따라서 쿼리 <i>Q</i><sub><i>n</i></sub>이 다른 모든 키보다 하나의 키 <i>K</i><sub><i>m</i></sub>과 훨씬 강하게 일치하면 "
        "해당 어텐션 점수 <i>A</i><sub><i>n</i>,<i>m</i></sub>은 1에 가까워지고, 검색된 값 <i>Y</i><sub><i>n</i></sub>은 그 키에 대응하는 값 <i>V</i><sub><i>m</i></sub>이 된다. "
        "반면 여러 키와 동등하게 일치하면 <i>Y</i><sub><i>n</i></sub>은 해당 값들의 평균이 된다."
    ),
    "p92-b21": "이는 다음과 같이 구현할 수 있다:",
    "p93-b11": "마스크드 소프트아그맥스",
    "p93-b12": (
        "그림 4.12: 어텐션 연산자 <i>Y</i> = att(<i>Q</i>, <i>K</i>, <i>V</i>)는 먼저 <i>QK</i><sup><i>T</i></sup>의 쿼리별 소프트아그맥스로 "
        "어텐션 행렬 <i>A</i>를 계산하며, 정규화 전에 상수 행렬 <i>M</i>으로 마스킹할 수 있다. "
        "이 어텐션 행렬은 드롭아웃 층을 거친 뒤 <i>V</i>와 곱해져 결과 <i>Y</i>를 얻는다. "
        "<i>M</i>의 대각선 및 그 아래를 1로, 위를 0으로 채우면 연산자를 인과적(causal)으로 만들 수 있다."
    ),
    "p94-b0": (
        "이 연산자는 그림 4.12처럼 보통 두 가지 방식으로 확장된다. 첫째, 소프트아그맥스 정규화 전에 어텐션 행렬에 불리언 행렬 <i>M</i>을 곱해 "
        "마스킹할 수 있다. 예를 들어 <i>M</i>의 대각선과 그 아래를 1로, 위를 0으로 두면 연산자를 인과적으로 만들어 "
        "<i>Y</i><sub><i>q</i></sub>가 <i>q</i>보다 큰 인덱스 <i>k</i>의 키와 값에 의존하지 않도록 한다. "
        "둘째, 어텐션 행렬에 <i>V</i>를 곱하기 전에 드롭아웃 층(§ 4.5 참조)을 통과시켜 훈련 시 일반적인 이점을 얻는다."
    ),
    "p94-b1": (
        "모든 쿼리/키 쌍에 대해 내적을 계산하므로 어텐션 연산자의 <u>계산 비용(computational cost)</u>은 시퀀스 길이의 제곱에 비례한다. "
        "일부 응용은 수만 개 이상의 토큰 시퀀스를 처리해야 하므로 이는 문제가 된다. "
        "이 비용을 줄이기 위해 국소 윈도우 밀집 어텐션과 장거리 희소 어텐션을 결합하거나 [Beltagy et al., 2020], "
        "행렬 곱의 결합법칙을 활용해 쿼리와 곱하기 전에 키-값 곱을 먼저 계산하도록 연산자를 선형화하는 [Katharopoulos et al., 2020] 등 "
        "다양한 시도가 이루어졌다."
    ),
    "p95-b34": (
        "그림 4.13: 멀티헤드 어텐션 층은 <i>h</i> = 1, ..., <i>H</i>개의 각 헤드마다 입력 시퀀스 <i>X</i><sup><i>Q</i></sup>, <i>X</i><sup><i>K</i></sup>, <i>X</i><sup><i>V</i></sup>의 "
        "개별 원소에 파라미터화된 선형 변환을 적용해 시퀀스 <i>Q</i>, <i>K</i>, <i>V</i>를 얻고, 이를 어텐션 연산자로 처리해 <i>Y</i><sub><i>h</i></sub>를 계산한다. "
        "이 <i>H</i>개의 시퀀스를 특징 차원을 따라 이어붙인 뒤 각 원소를 마지막 선형 연산자에 통과시켜 최종 결과 시퀀스 <i>Y</i>를 얻는다."
    ),
    "p96-b0": "멀티헤드 어텐션 층",
    "p96-b1": (
        "파라미터가 없는 이 어텐션 연산자는 그림 4.13에 나타난 <u>멀티헤드 어텐션(Multi-Head Attention)</u> 층의 핵심 요소다. "
        "이 층의 구조는 몇 가지 <u>하이퍼파라미터</u>—헤드 수 <i>H</i>와 세 묶음의 훈련 가능한 <i>H</i>개 가중치 행렬의 형상—로 정의된다:"
    ),
    "p96-b2": (
        "• 크기가 <i>H</i> × <i>D</i> × <i>D</i><sub><i>QK</i></sub>인 <i>W</i><sup><i>Q</i></sup>,<br>"
        "• 크기가 <i>H</i> × <i>D</i> × <i>D</i><sub><i>QK</i></sub>인 <i>W</i><sup><i>K</i></sup>,<br>"
        "• 크기가 <i>H</i> × <i>D</i> × <i>D</i><sub><i>V</i></sub>인 <i>W</i><sup><i>V</i></sup>,"
    ),
    "p96-b3": (
        "이들은 입력에서 각각 쿼리, 키, 값을 계산하며, 크기가 <i>HD</i><sub><i>V</i></sub> × <i>D</i>인 마지막 가중치 행렬 <i>W</i><sup><i>O</i></sup>는 "
        "헤드별 결과를 집계한다."
    ),
    "p96-b4": "이 층은 세 시퀀스를 입력으로 받는다:",
    "p96-b5": (
        "• 크기가 <i>N</i><sub><i>Q</i></sub> × <i>D</i>인 <i>X</i><sup><i>Q</i></sup>,<br>"
        "• 크기가 <i>N</i><sub><i>KV</i></sub> × <i>D</i>인 <i>X</i><sup><i>K</i></sup>,<br>"
        "• 크기가 <i>N</i><sub><i>KV</i></sub> × <i>D</i>인 <i>X</i><sup><i>V</i></sup>,"
    ),
    "p96-b6": "이로부터 <i>h</i> = 1, ..., <i>H</i>에 대해 다음을 계산한다:",
    "p96-b18": (
        "이 시퀀스 <i>Y</i><sub>1</sub>, ..., <i>Y</i><sub><i>H</i></sub>를 특징 차원을 따라 이어붙이고, 결과 시퀀스의 각 원소에"
    ),
    "p97-b3": (
        "§ 5.3과 그림 5.6에서 보게 되겠지만, 이 층은 두 가지 모델 하위 구조를 만드는 데 쓰인다. "
        "세 입력 시퀀스 <i>X</i><sup><i>Q</i></sup>, <i>X</i><sup><i>K</i></sup>, <i>X</i><sup><i>V</i></sup>가 모두 같은 <u>셀프 어텐션(self-attention) 블록</u>과 "
        "<i>X</i><sup><i>K</i></sup>와 <i>X</i><sup><i>V</i></sup>가 같은 <u>크로스 어텐션(cross-attention) 블록</u>이다."
    ),
    "p97-b4": (
        "마스킹이 없을 때 어텐션 연산자, 그리고 이에 따라 멀티헤드 어텐션 층은 키와 값의 순열에 대해 <u>불변(invariant)</u>이고 "
        "쿼리의 순열에 대해서는 결과 텐서도 동일하게 순열되므로 <u>등변(equivariant)</u>이라는 점에 주목할 만하다."
    ),
    "p98-b0": "4.9 토큰 임베딩",
    "p98-b1": (
        "많은 상황에서 이산 토큰을 벡터로 변환해야 한다. 이는 정수를 벡터로 직접 사상하는 룩업 테이블로 구성된 "
        "<u>임베딩 층(embedding layer)</u>으로 수행할 수 있다."
    ),
    "p98-b2": (
        "이러한 층은 두 가지 <u>하이퍼파라미터</u>—가능한 토큰 값의 개수 <i>N</i>과 출력 벡터의 차원 <i>D</i>—와 "
        "훈련 가능한 하나의 <i>N</i> × <i>D</i> 가중치 행렬 <i>M</i>으로 정의된다."
    ),
    "p98-b3": (
        "차원이 <i>D</i><sub>1</sub> × ··· × <i>D</i><sub><i>K</i></sub>이고 값이 {0, ..., <i>N</i> − 1}인 정수 텐서 <i>X</i>가 입력으로 주어지면, "
        "이 층은 차원이 <i>D</i><sub>1</sub> × ··· × <i>D</i><sub><i>K</i></sub> × <i>D</i>인 실수 텐서 <i>Y</i>를 다음과 같이 반환한다:"
    ),
    "p99-b0": "4.10 위치 인코딩",
    "p99-b1": (
        "<u>완전 연결 층</u>의 처리는 입력 텐서 내 특징의 위치와 출력 텐서 내 결과 활성화의 위치 모두에 특정적인 반면, "
        "<u>합성곱 층</u>과 <u>멀티헤드 어텐션 층</u>은 텐서 내 절대 위치를 알지 못한다. "
        "이는 정상 신호를 다루는 데 유리한 강력한 <u>불변성(invariance)</u>과 <u>귀납 편향</u>의 핵심이다."
    ),
    "p99-b2": (
        "그러나 적절한 처리를 위해 절대 위치 정보에 접근해야 하는 상황에서는 문제가 될 수 있다. "
        "예를 들어 장면의 통계가 완전히 정상적이지 않은 이미지 합성이나, 단어의 상대적 위치가 문장의 의미를 크게 좌우하는 자연어 처리가 그렇다."
    ),
    "p99-b3": (
        "이 문제를 해결하는 표준 방법은 모든 위치의 특징 표현에 텐서 내 위치에 따라 달라지는 특징 벡터인 "
        "<u>위치 인코딩(positional encoding)</u>을 더하거나 이어붙이는 것이다. "
        "이 위치 인코딩은 다른 층 파라미터처럼 학습할 수도 있고 해석적으로 정의할 수도 있다."
    ),
    "p99-b4": "예를 들어 원래의 <u>트랜스포머</u> 모델에서는",
    "p100-b0": (
        "<i>D</i>차원 벡터 열에 대해 Vaswani et al. [2017]은 다양한 주파수의 사인과 코사인 열로 시퀀스 인덱스의 인코딩을 더한다:"
    ),
}


def main() -> None:
    path = Path("translations/ch04.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    matched = 0
    for rec in data:
        rid = rec["id"]
        if rid in KEEP_ORIGINAL:
            rec["allow_replace"] = False
            rec["target"] = ""
        elif rid in TRANSLATIONS:
            rec["allow_replace"] = True
            rec["target"] = TRANSLATIONS[rid]
            matched += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {matched}/{len(TRANSLATIONS)} entries in {path}")


if __name__ == "__main__":
    main()
