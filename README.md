# OCR-LLM 기반 데이터 마스킹 앱

## 폴더 구조
```
.
|
|---📂 app.py                         # 메인 실행 파일(GUI 시작점)
|
|---📂 ui/                            # 사용자 인터페이스 관점
|   |---📄 main_window.py             # 메인 UI 코드
|   |---📂 widgets/                   # 커스텀 위젯
|   |---📂 assets/                    # 아이콘, 이미지 등 리소스
|
|---📂 core/                          # 핵심 로직(비즈니스 로직)
|   |---📄 ocr_engine.py              # OCR 처리
|   |---📄 utils.py                   # 공통 유틸 함수 (파일 관리 등)
|
|---📂 docs/
|   |---📂 ocr/                       # OCR 관련 참고자료
|
|---.gitignore
|---📄 requirements.txt
ㄴ--📄 README.md

```