<div align="center">

<img src="https://raw.githubusercontent.com/Project-Leafy/.github/main/assets/banner.svg" alt="Leafy — 사진 한 장으로 식물을 알아보고, AI로 진단하고, 때맞춰 챙겨 주는 반려식물 케어 서비스" width="100%">

식물을 처음 키우는 사람이 겪는 **"이 식물 이름이 뭐지?"**, **"왜 잎이 시들지?"**, **"물은 언제 줘야 하지?"** 를 한 앱에서 해결합니다.

</div>

---

## 🌿 Leafy는

식물을 처음 들이면 막히는 순간이 세 번 옵니다. **이름을 모르고**, **아파도 이유를 모르고**, **언제 뭘 해 줘야 할지 모릅니다.**
Leafy는 이 세 순간을 각각 **AI 식별 → AI 진단 → 스마트 알림**으로 풀고, 키운 기록이 쌓일수록 **나에게 맞는 다음 식물**까지 추천합니다.

- 🌧️ **날씨를 아는 알림:** 매일 아침 기상청 예보를 확인해, 비 오는 날은 물주기 알림 문구를 바꿔 보냅니다.
- 🩺 **진단 뒤에도 챙김:** 진단으로 끝내지 않고 D+2에는 관리 팁을, D+5에는 "닥터 리피"가 증상이 가라앉았는지 묻고 나아지지 않으면 재진단을 권합니다.
- 📊 **내 기록으로 추천:** 설문 답변에 실제 물주기 습관과 잘 키운/떠나보낸 식물의 특성을 더해 추천 점수를 매깁니다.
- 🐾 **반려동물 배려:** 반려동물이 있다고 답하면 독성 식물은 추천에서 뺍니다.

## 🪴 이렇게 써요

```mermaid
flowchart LR
    A["📷 사진 찍기"] --> B["🔍 AI가 종 식별"]
    B --> C["🪴 내 식물 등록<br/>별명 · 입양일"]
    C --> D["📅 관리 일정 설정<br/>물주기 · 분갈이 · 비료"]
    D --> E["🔔 매일 아침<br/>카카오톡 알림"]
    E --> F["📔 성장 일지 기록"]
    F -->|"잎이 이상해요"| G["🩺 AI 진단<br/>병명 · 처방"]
    G -->|"D+2 팁 · D+5 확인"| E
    F --> H["🌱 다음 식물 추천<br/>253종 중 TOP 10"]
```

1. **등록:** 식물 사진을 찍으면 Plant.id가 종을 알아내고, 관리 팁과 적정 온습도가 붙은 "내 식물"로 등록됩니다.
2. **관리:** 물주기·분갈이·비료 일정을 정해 두면 그날 아침 카카오톡으로 할 일을 알려 줍니다.
3. **기록:** 사진 일지로 자라는 모습을 남기고, 입양 100일·1년 같은 기념일도 챙겨 줍니다.
4. **진단:** 잎이 노래지거나 반점이 생기면 사진 한 장으로 병해충을 진단하고 처방을 받습니다.
5. **확장:** 키운 경험이 쌓이면 내 환경에서 잘 자랄 식물을 추천받고, 주변 꽃집도 지도로 찾습니다.

## ✨ 주요 기능

| | 기능 | 한 줄 설명 |
| :-: | :-- | :-- |
| 📷 | **AI 식물 식별** | 사진을 찍으면 어떤 식물인지 알려 주고 바로 내 식물로 등록 |
| 🩺 | **AI 건강 진단** | 잎 사진으로 병해충을 진단하고 처방과 후속 관리(D+2 팁, D+5 상태 확인)까지 안내 |
| 📔 | **성장 일지** | 식물별 사진 일지와 전체 피드 |
| 📅 | **관리 캘린더** | 물주기·분갈이·비료 일정 관리 |
| 🔔 | **스마트 알림** | 카카오톡으로 오늘 할 일 알림 (비 오는 날은 날씨 반영), 입양 기념일 알림 |
| 🌱 | **맞춤 추천** | 내 환경·경험과 키운 기록을 분석해 식물 253종 중 TOP 10 추천 (반려동물 독성 식물 제외) |
| 📚 | **식물 백과** | 농사로·공기정화식물 공공데이터로 만든 253종 사전 검색 |
| 🗺️ | **주변 식물가게** | 근처 꽃집·화원을 카카오 지도로 찾기 |

## ⏰ Leafy의 하루

사용자가 앱을 열지 않아도 서버가 매일 알아서 챙깁니다.

| 시각 (KST) | 하는 일 |
| :-- | :-- |
| 🌙 03:00 | 사용자별 물주기 패턴과 잘 자란·시든 식물의 특성을 분석해 추천 가중치를 갱신 |
| ☀️ 08:00 | 오늘 할 일(물주기·분갈이·비료) 카카오톡 알림, 비 예보가 있으면 문구 조정 |
| 🩺 09:00 | 진단 후속 케어: D+2 관리 팁, D+5 상태 확인 |
| 🎂 10:00 | 입양 기념일 알림 (1·3·7·14·30·100·200·300일, 1주년, 2주년) |

## 🏗️ 서비스 구성

```mermaid
flowchart LR
    U["📱 사용자"] --> F["frontend<br/>HTML · CSS · Vanilla JS"]
    F --> A["api-server<br/>Spring Boot"]
    A --> DB[("PostgreSQL<br/>사용자 · 식물 · 일지")]
    A --> S3[("S3<br/>사진")]
    A -->|"식별 · 진단"| P["Plant.id"]
    A -->|"로그인 · 알림 · 지도"| K["Kakao"]
    A -->|"날씨"| W["기상청 단기예보"]
    A -->|"식물 원천 데이터"| G["농사로 · 공기정화식물"]
```

## 📦 저장소

| 저장소 | 설명 | 기술 |
| :-- | :-- | :-- |
| [**api-server**](https://github.com/Project-Leafy/api-server) | REST API, AI 식별·진단 연동, 알림 스케줄러, 추천 배치 | Java 17 · Spring Boot 3 · JPA · PostgreSQL |
| [**frontend**](https://github.com/Project-Leafy/frontend) | 모바일 웹 화면 12종 (로그인, 홈, 식물 등록, 진단, 캘린더, 추천, 백과, 주변 가게 등) | HTML · CSS · JavaScript · Nginx |

## 🛠️ 기술 스택

![Java](https://img.shields.io/badge/Java_17-007396?logo=openjdk&logoColor=white)
![Spring Boot](https://img.shields.io/badge/Spring_Boot-6DB33F?logo=springboot&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Nginx](https://img.shields.io/badge/Nginx-009639?logo=nginx&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?logo=amazonaws&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)

## 👥 Team

| <a href="https://github.com/gicks04"><img src="https://github.com/gicks04.png" width="80"/></a> | <a href="https://github.com/galgalrobot"><img src="https://github.com/galgalrobot.png" width="80"/></a> | <a href="https://github.com/tthing55"><img src="https://github.com/tthing55.png" width="80"/></a> |
| :-: | :-: | :-: |
| [@gicks04](https://github.com/gicks04) | [@galgalrobot](https://github.com/galgalrobot) | [@tthing55](https://github.com/tthing55) |
