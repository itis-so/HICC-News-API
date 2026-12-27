# HICC News Articles API

## 1. 프로젝트 소개

HICC News Articles API는 뉴스 기사를 생성, 조회, 수정, 삭제할 수 있는 REST API 서버입니다.

Python과 FastAPI를 사용하여 구현했으며, SQLite 데이터베이스를 이용해 기사 데이터를 저장합니다.

## 2. 개발 언어 및 프레임워크

- Python 3.12.5
- FastAPI
- SQLite
- Uvicorn
- VS Code
- Postman

## 3. 설치 및 실행 방법

### 3-1. 프로젝트 다운로드

```bash
git clone https://github.com/itis-so/HICC-News-API.git
cd HICC-News-API
```

### 3-2. 가상환경 생성 및 활성화

Windows PowerShell 기준입니다.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3-3. 필요한 라이브러리 설치

```bash
pip install fastapi uvicorn
```

### 3-4. 서버 실행

```bash
uvicorn main:app --reload --port 8080
```

서버가 실행되면 다음 주소에서 API에 접근할 수 있습니다.

- API 서버: http://localhost:8080
- API 문서: http://localhost:8080/docs

서버를 종료하려면 터미널에서 `Ctrl + C`를 누릅니다.

## 4. API 기능

- GET /api/articles

전체 기사 목록 조회

- GET /api/articles/{id}

특정 기사 조회

- POST /api/articles

새 기사 생성

- PUT /api/articles/{id}

기존 기사 수정

- DELETE /api/articles/{id}

기사 삭제

## 5. 데이터 저장

SQLite 데이터베이스를 사용하여 기사 데이터를 저장합니다.

서버를 종료한 후 다시 실행해도 기존 기사 데이터가 유지됩니다.

## 6. 예외 처리

- 잘못된 입력: 400 Bad Request
- 존재하지 않는 기사 조회: 404 Not Found
- 존재하지 않는 기사 수정: 404 Not Found
- 존재하지 않는 기사 삭제: 404 Not Found
- 기사 생성 성공: 201 Created
- 기사 삭제 성공: 204 No Content

## 7. 검증

Postman을 이용하여 API의 CRUD 기능 및 예외 처리를 테스트했습니다.

테스트 결과는 프로젝트의 `테스트 결과` 폴더에서 확인할 수 있습니다.