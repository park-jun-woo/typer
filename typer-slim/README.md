<p align="center">
  <a href="https://typer.tiangolo.com"><img src="https://typer.tiangolo.com/img/logo-margin/logo-margin-vector.svg" alt="Typer"></a>
</p>
<p align="center">
    <em>Python 타입 힌트로 CLI를 쉽게 만드는 Typer</em>
</p>
<p align="center">
<a href="https://github.com/fastapi/typer/actions?query=workflow%3ATest+event%3Apush+branch%3Amaster" target="_blank">
    <img src="https://github.com/fastapi/typer/actions/workflows/test.yml/badge.svg?event=push&branch=master" alt="Test">
</a>
<a href="https://github.com/fastapi/typer/actions?query=workflow%3APublish" target="_blank">
    <img src="https://github.com/fastapi/typer/workflows/Publish/badge.svg" alt="Publish">
</a>
<a href="https://coverage-badge.samuelcolvin.workers.dev/redirect/fastapi/typer" target="_blank">
    <img src="https://coverage-badge.samuelcolvin.workers.dev/fastapi/typer.svg" alt="Coverage">
<a href="https://pypi.org/project/typer" target="_blank">
    <img src="https://img.shields.io/pypi/v/typer?color=%2334D058&label=pypi%20package" alt="Package version">
</a>
</p>

---

**문서**: <a href="https://typer.tiangolo.com" target="_blank">https://typer.tiangolo.com/tutorial/typer-command/</a>

**소스 코드**: <a href="https://github.com/fastapi/typer" target="_blank">https://github.com/fastapi/typer</a>

---

Typer는 Python 타입 힌트를 이용해 만들기 쉽고 사용하기 편리한 명령줄 프로그램을 작성하는 라이브러리입니다.

스크립트를 자동으로 CLI로 변환해 실행하는 도구도 제공합니다.

## `typer-slim`

⚠️ 이 패키지를 설치하지 마세요. ⚠️

`typer-slim`는 `typer`를 의존성으로 지정하는 역할만 합니다.

예전에는 `rich`, `shellingham`, `typer` 명령을 제외한 경량 버전이었습니다.

0.22.0부터는 경량판 지원을 중단해 Typer 전체를 설치합니다.

Rich를 끄려면 환경 변수 `TYPER_USE_RICH`를 `False` 또는 `0`으로 지정하세요.

기존 `typer-slim` 의존 프로젝트를 최신 `typer`로 이전할 수 있게 남겨 둔 패키지입니다.

이 패키지를 **설치하지 마세요.**

다음 명령으로 설치하세요.

```bash
pip install typer
```

이 패키지는 지원 종료 대상으로 앞으로 업데이트와 새 버전 배포가 중단됩니다.

## 라이선스

MIT 라이선스가 적용됩니다.
