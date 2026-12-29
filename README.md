# AI-Language-Assistant
구글 번역기와 Deep Translator API와 NLP 서비스를 활용한 맞춤형 AI 번역 프로그램입니다. AI 번역기로 시작해서 학업 관련 논문, 지문 요약 등 번역기에서 확장한 다용도 프로그램을 목표로 하고 있습니다.

# 프로젝트 개발 동기
영국, 프랑스 등 많은 해외 유학생 생활을 통해 저뿐만이 아닌 많은 학생들과 일부 선생님들까지 언어 장벽으로 인한 어려움을 겪는다는 것을 느꼈습니다. 그래서 이러한 어려움들을 조금이나마 해결하고 싶은 생각에 이 프로젝트 개발을 시작하게 되었습니다. 기본적인 의사소통부터 이메일, 긴 문서까지 언어가 개입되는 요소들이 국제 사회에서는 다방면으로 퍼져있기에 최대한 많은 측면을 해결할 수 있도록 여러 방면으로 실행이 가능한 AI 기반 번역 프로그램을 만들겠다는 목표를 세우게 되었습니다.

## 프로그램 주요 기능
- 여러개의 언어 선택 가능: 다국어 번역 지원
- 자연스러운 어조 선택: API를 통한 자연스러운 번역
- 간단한 방식으로 번역 가능: 쉽고 간편한 UI

## 기술
- Python 3
- DeepL API
- spaCy (NLP)

## 실행 모습
![image alt](https://github.com/Minjae1015/AI-Language-Assistant/blob/ed1e376202503a9a9ee43959ca067f1818e4a319/Screenshot%202026-12-29%20at%2018.39.02.png)

## 버전 기록    

### Version 2.2
- spaCy NLP 서비스 적용으로 향상된 언어별 번역 성능
- 프로그램 인터페이스 개선
- GROQ AI API 요약 기능 추가
- 어조 검사 수정

### Version 2.1
- 접근성을 위해 언어 변경
- DeepL API 적용으로 향상된 성능
- 더 간단하고 정돈된 인터페이스

### Version 2.0
- AI 기능으로 문장 분석 기능 추가
- 인공지능을 활용해 여러 기능 확장 가능

### Version 1.9
- 입력과 출력 단어와 글자 개수 분석 기능 추가

### Version 1.8
- 번역 기록 삭제 기능 추가
- 삭제 전 확인 기능 추가

### Version 1.7
- 번역 기록 txt 파일로 저장
- 프로그램 종료 시에도 파일 유지

### Version 1.6
- 프로그램 실행 순서 개선
- 번역 기록 방식 개선

### Version 1.5 
- 번역 기록 저장 기능 추가
- 자연스러워진 프로그램 작동 방식

### Version 1.4 
- 번역 반복 기능 추가
- 번역 프로그램 종료 기능 추가

### Version 1.3 
- 숫자 입력 오류 대응 기능 추가
- 번역할 문장 입력 오류 대응 기능 추가

### Version 1.2 
- 숫자를 이용한 편리한 언어 선택 기능 추가
- 언어 자동 감지 기능 추가

### Version 1.1 
- 여러 언어 지원 기능 추가
- 입력과 출력 언어 선택 가능 추가

### Version 1.0 
- 구글 번역기와 딥 번역기의 API를 이용한 기본적인 번역 프로그램

## 다운로드 및 실행 방법 

### 1. Git을 이용하여 다운로드 
터미널(또는 CMD)을 열고 아래 명령어를 입력하여 저장소를 복제합니다.
```bash
git clone [https://github.com/Minjae1015/AI-Language-Assistant.git](https://github.com/Minjae1015/AI-Language-Assistant.git)
cd AI-Language-Assistant
```

### 2. Python 패키지 및 spaCy 모델 설치
Python 3(`python3` 및 `pip`)가 설치되어 있는지 확인합니다. 이 스크립트는 기본 내장 모듈(`os`, `json`, `urllib.request`, `urllib.parse`)과 함께 `spacy` 및 영어 언어 모델(`en_core_web_sm`)을 사용합니다.
```bash
pip install spacy
python3 -m spacy download en_core_web_sm
```

### 3. macOS SSL 인증서 설치 (필요한 경우)
macOS에서 Python을 새로 설치한 후 HTTPS 요청 시 SSL 인증서 오류가 발생하면 아래 명령어로 인증서 설치 스크립트를 실행합니다. (예: Python 3.12 기준)
```bash
/Applications/Python\ 3.12/Install\ Certificates.command
```

### 4. DeepL API 키 설정
현재 터미널 세션에서 `DEEPL_KEY` 환경 변수를 설정합니다.
```bash
export DEEPL_KEY="your_deepl_api_key_here"
```
macOS(`zsh`)에서 터미널을 새로 열 때마다 자동으로 적용되게 하려면 위 `export` 줄을 `~/.zshrc` 파일에 추가한 뒤 `source ~/.zshrc`로 적용합니다.

### 5. `input.txt` 준비 및 실행
프로젝트 폴더 안에 번역할 내용을 담은 `input.txt` 파일을 생성한 뒤 스크립트를 실행합니다.
```bash
python3 your_script_name.py
```
`[1] Translate` 선택 시 `input.txt` 파일이 없거나 비어 있으면 안내 메시지를 출력한 뒤 메뉴로 돌아갑니다.