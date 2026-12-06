<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Project-Leafy/.github/main/assets/logo-wordmark-dark.svg">
  <img src="https://raw.githubusercontent.com/Project-Leafy/.github/main/assets/logo-wordmark-light.svg" alt="Leafy" width="360">
</picture>

### 사진 한 장으로 식물을 알아보고, AI로 진단하고, 때맞춰 챙겨 주는 반려식물 케어 서비스

식물을 처음 키우는 사람이 겪는 **"이 식물 이름이 뭐지?"**, **"왜 잎이 시들지?"**, **"물은 언제 줘야 하지?"** 를 한 앱에서 해결합니다.

</div>

---

## ✨ 주요 기능

| | 기능 | 한 줄 설명 |
| :-: | :-- | :-- |
| 📷 | **AI 식물 식별** | 사진을 찍으면 어떤 식물인지 알려 주고 바로 내 식물로 등록 |
| 🩺 | **AI 건강 진단** | 잎 사진으로 병해충을 진단하고 처방과 후속 관리(D+2 팁, D+5 상태 확인)까지 안내 |
| 📔 | **성장 일지** | 식물별 사진 일지와 전체 피드 |
| 📅 | **관리 캘린더** | 물주기·분갈이·비료 일정 관리 |
| 🔔 | **스마트 알림** | 카카오톡으로 오늘 할 일 알림 (비 오는 날은 날씨 반영), 입양 기념일 알림 |
| 🌱 | **맞춤 추천** | 내 환경·경험과 키운 기록을 분석해 식물 253종 중 TOP 10 추천 (반려동물 독성 식물 제외) |
| 🗺️ | **주변 식물가게** | 근처 꽃집·화원을 지도로 찾기 |

## 🏗️ 서비스 구성

```mermaid
flowchart LR
    U["📱 사용자"] --> F["frontend<br/>HTML · CSS · Vanilla JS"]
    F --> A["api-server<br/>Spring Boot"]
    A --> DB[("PostgreSQL · S3")]
    A --> X["Plant.id · Kakao · 기상청 · 농사로"]
```

## 📦 저장소

| 저장소 | 설명 | 기술 |
| :-- | :-- | :-- |
| [**api-server**](https://github.com/Project-Leafy/api-server) | REST API, AI 식별·진단 연동, 알림 스케줄러, 추천 배치 | Java 17 · Spring Boot 3 · JPA · PostgreSQL |
| [**frontend**](https://github.com/Project-Leafy/frontend) | 모바일 웹 화면 12종 | HTML · CSS · JavaScript · Nginx |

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
