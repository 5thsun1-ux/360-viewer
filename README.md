# 국화 360° · Gukhwa

정면 설정화와 시점별 그림을 겹쳐 회전하는 오프라인 2D 캐릭터 뷰어입니다. 수평 8방향과 위쪽 시점에서 의상, 머리 장식, 소품을 바꿀 수 있습니다.

## 2D 원화 색상 · Blue v8

국화의 **속옷 깃, 국화 장식의 머리 리본, 치마 허리끈, 바지, 신발 바탕**은 모두 같은 청록색 `#94BCC1`(RGB 148, 188, 193)을 씁니다. 속옷 깃의 중간색을 기준으로 하며, 주름의 명암과 윤곽선, 신발의 금색 테두리는 유지합니다.

[바지 차림 원화 9장](artwork/pants/) · [치마 차림 원화 9장](artwork/skirt/) · [색상 비교](https://5thsun1-ux.github.io/360-viewer/Gukhwa-check.html#blue)

## 웹에서 바로 열기

**[국화 360° 뷰어 실행](https://5thsun1-ux.github.io/360-viewer/)** · [착용 상태 점검표](https://5thsun1-ux.github.io/360-viewer/Gukhwa-check.html) · [그림이 포함된 제작 가이드](https://5thsun1-ux.github.io/360-viewer/docs/Gukhwa-360-Guide.html)

GitHub 파일 목록에서 HTML을 선택하면 소스 보기 화면이 열립니다. 위 링크를 사용하면 다운로드 없이 실행됩니다.

## 오프라인에서 사용하기

GitHub에서 **Code → Download ZIP**을 선택하고 압축을 푼 뒤 **Gukhwa-360.html**을 브라우저에서 여세요. 같은 폴더에 **Gukhwa-assets.js**가 있어야 합니다. 인터넷 연결은 필요 없습니다. 비교표와 HTML 가이드는 각각 단독으로 열 수 있습니다.

뷰어를 한 파일로 배포하려면 아래 빌드 명령으로 원본과 동일한 `build/Gukhwa-360.html`을 생성하세요.

| 파일 | 용도 |
| --- | --- |
| [Gukhwa-360.html](Gukhwa-360.html) | Blue v8 뷰어 |
| [Gukhwa-check.html](Gukhwa-check.html) | 청록색 통일 전후 비교, 48개 조합 × 9개 시점, 목 부분 확대 |
| [Gukhwa-360-Guide.html](docs/Gukhwa-360-Guide.html) | 그림을 포함한 대화형 제작 지시서 |
| [Gukhwa-360-Guide.md](docs/Gukhwa-360-Guide.md) | 편집하거나 AI에 전달할 제작 지시서 |

- 좌우 드래그로 회전하고 위아래 드래그로 정면에 돌아갑니다. 짧게 탭하면 90° 이동합니다.
- 핀치와 휠로 확대합니다. 길게 누르거나 H를 눌러 메뉴를 숨기고 다시 표시합니다.
- 왼쪽은 겉옷과 치마, 오른쪽은 모자와 비녀, 국화 장식, 향로입니다.
- 방향키 좌우는 45° 이동, 위는 정수리, 아래는 정면입니다.

## 소스 편집과 빌드

Python 3.10 이상을 권장합니다. 아래 명령은 저장소 루트에서 실행합니다. 뷰어를 열거나 빌드만 할 때는 별도 패키지가 필요 없습니다.

```sh
python tools/build.py --verify
```

첫 실행 시 Gukhwa-360.html과 Gukhwa-assets.js에 포함된 원화와 부품 이미지 15개를 src/assets에 풀고 src/viewer.html.in을 사용해 build/Gukhwa-360.html을 만듭니다. --verify는 수정 전 배포본과의 바이트 일치 여부를 검사합니다. --unpack은 빠진 원본만 다시 풉니다. 기존 이미지 파일은 덮어쓰지 않습니다.

템플릿 또는 추출한 부품을 수정한 다음에는 아래처럼 실행합니다. 이미지 슬롯의 순서는 원본에 맞게 유지하세요. 그림을 바꿨다면 재현을 위해 완성된 HTML도 함께 보관하세요. 추출한 이미지는 기본적으로 Git에서 제외됩니다.

```sh
python tools/build.py
```

## 상태 검사와 비교표 생성

가상 환경에서 아래 명령을 실행하세요. 별도 Chromium을 사용하려면 CHROMIUM_PATH 환경 변수에 실행 파일 경로를 지정할 수 있습니다.

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python tools/check.py
```

tools/inspect.js는 뷰어 내부 상태와 좌표에 맞춘 검사 코드입니다. 3개 화면 크기에서 치마 전환과 복귀를 확인하고 432개 화면의 상태 및 바깥 경계를 검사합니다. 수평 192쌍에서는 향로 전후 목 주변의 녹색 채널 차이를 검사합니다. 내부 잘림과 옷 주름은 비교표에서 직접 확인하세요. 다른 캐릭터나 좌표계를 사용할 때는 검사 영역도 조정해야 합니다.

- build/Gukhwa-check.html에 기존 배포 기준과 로컬 빌드를 비교하는 표가 생성됩니다.
- build/sheet-0.jpg부터 sheet-5.jpg까지는 머리 상태별 화면 모음입니다.
- build/errors.json에 목 차이나 브라우저 오류가 기록됩니다. 실행 중단 오류는 터미널에서 확인하세요.

## 가이드 편집

Pandoc이 설치된 환경에서 docs/Gukhwa-360-Guide.md를 편집한 후 다음 명령을 실행합니다.

```sh
python tools/guide.py
```

build/Gukhwa-360-Guide.html에 새 문서가 생성됩니다. 기존 가이드의 11개 장 순서와 Blue v8 이미지 자료를 사용합니다. 새로운 캐릭터에 맞추려면 예시 이미지와 검사 좌표도 교체하세요. 모든 빌드 결과는 검토 후 배포본에 반영합니다.
