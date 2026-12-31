> **[filefunc](https://github.com/park-jun-woo/filefunc)으로 [typer](https://github.com/fastapi/typer)를 리팩터링한 포크입니다.** 원본과 동일하게 테스트 1,155개를 통과했습니다. [리팩터링 보고서](#filefunc-리팩터링-보고서)를 참고하세요.

<p align="center">
  <a href="https://typer.tiangolo.com"><img src="https://typer.tiangolo.com/img/logo-margin/logo-margin-vector.svg#only-light" alt="Typer"></a>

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

**문서**: <a href="https://typer.tiangolo.com" target="_blank">https://typer.tiangolo.com</a>

**소스 코드**: <a href="https://github.com/fastapi/typer" target="_blank">https://github.com/fastapi/typer</a>

---

Typer는 Python 타입 힌트로 만들기 쉽고 사용하기 편리한 <abbr title="터미널에서 실행하는 명령줄 인터페이스">CLI</abbr> 프로그램을 작성하는 라이브러리입니다.

스크립트를 자동으로 CLI로 변환해 실행하는 도구도 제공합니다.

주요 기능은 다음과 같습니다.

* **직관적인 작성** 편집기 자동 완성으로 디버깅과 문서 확인에 드는 시간을 줄입니다.
* **편리한 사용** 도움말과 셸 자동 완성을 제공합니다.
* **간결한 코드** 매개변수 선언 하나를 여러 기능에 활용해 중복 코드와 오류를 줄입니다.
* **간단한 시작** 가져오기와 함수 호출 한 줄씩만 추가해도 됩니다.
* **확장성** 옵션과 인수를 조합하고 복잡한 하위 명령 그룹을 구성할 수 있습니다.
* **스크립트 실행** 내부에서 Typer를 사용하지 않은 스크립트도 `typer` 명령으로 CLI처럼 실행합니다.

## CLI를 위한 FastAPI

**Typer**는 <a href="https://fastapi.tiangolo.com" class="external-link" target="_blank">FastAPI</a>의 동생 격으로 CLI를 위한 FastAPI입니다.

## 설치

<a href="https://typer.tiangolo.com/virtual-environments/" class="external-link" target="_blank">가상 환경</a>을 생성하고 활성화한 뒤 **Typer**를 설치하세요.

<div class="termy">

```console
$ pip install typer
---> 100%
Successfully installed typer rich shellingham
```

</div>

## 예제

### 최소 구성

* `main.py` 파일을 다음과 같이 작성하세요.

```Python
def main(name: str):
    print(f"Hello {name}")
```

이 스크립트 안에서 Typer를 사용하지 않아도 `typer` 명령으로 CLI처럼 실행할 수 있습니다.

### 실행

`typer` 명령으로 실행합니다.

<div class="termy">

```console
// Run your application
$ typer main.py run

// You get a nice error, you are missing NAME
Usage: typer [PATH_OR_MODULE] run [OPTIONS] NAME
Try 'typer [PATH_OR_MODULE] run --help' for help.
╭─ Error ───────────────────────────────────────────╮
│ Missing argument 'NAME'.                          │
╰───────────────────────────────────────────────────╯


// You get a --help for free
$ typer main.py run --help

Usage: typer [PATH_OR_MODULE] run [OPTIONS] NAME

Run the provided Typer app.

╭─ Arguments ───────────────────────────────────────╮
│ *    name      TEXT  [default: None] [required]   |
╰───────────────────────────────────────────────────╯
╭─ Options ─────────────────────────────────────────╮
│ --help          Show this message and exit.       │
╰───────────────────────────────────────────────────╯

// Now pass the NAME argument
$ typer main.py run Camila

Hello Camila

// It works! 🎉
```

</div>

간단한 스크립트라면 이 정도로도 충분히 유용합니다.

**참고** Python 패키지를 만들어 `--install-completion`으로 실행하거나 `typer` 명령을 사용하면 자동 완성이 작동합니다.

## 코드에서 Typer 사용하기

`main.py`를 다음과 같이 수정합니다.

```Python
import typer


def main(name: str):
    print(f"Hello {name}")


if __name__ == "__main__":
    typer.run(main)
```

이제 Python으로 직접 실행할 수 있습니다.

<div class="termy">

```console
// Run your application
$ python main.py

// You get a nice error, you are missing NAME
Usage: main.py [OPTIONS] NAME
Try 'main.py --help' for help.
╭─ Error ───────────────────────────────────────────╮
│ Missing argument 'NAME'.                          │
╰───────────────────────────────────────────────────╯


// You get a --help for free
$ python main.py --help

Usage: main.py [OPTIONS] NAME

╭─ Arguments ───────────────────────────────────────╮
│ *    name      TEXT  [default: None] [required]   |
╰───────────────────────────────────────────────────╯
╭─ Options ─────────────────────────────────────────╮
│ --help          Show this message and exit.       │
╰───────────────────────────────────────────────────╯

// Now pass the NAME argument
$ python main.py Camila

Hello Camila

// It works! 🎉
```

</div>

**참고** 같은 스크립트를 `typer`로 실행해도 됩니다.

## 예제 확장

지금까지는 가장 간단한 예제였습니다.

조금 더 복잡한 사례를 살펴보겠습니다.

### 하위 명령 두 개 만들기

`main.py`를 수정합니다.

`typer.Typer()` 앱을 만들고 매개변수가 있는 하위 명령 두 개를 추가합니다.

```Python hl_lines="3  6  11  20"
import typer

app = typer.Typer()


@app.command()
def hello(name: str):
    print(f"Hello {name}")


@app.command()
def goodbye(name: str, formal: bool = False):
    if formal:
        print(f"Goodbye Ms. {name}. Have a good day.")
    else:
        print(f"Bye {name}!")


if __name__ == "__main__":
    app()
```

위 코드는 다음과 같이 동작합니다.

* `typer.Typer` 앱을 직접 만듭니다.
    * 앞의 `typer.run`에서는 내부에서 자동으로 만들었습니다.
* `@app.command()`로 하위 명령 두 개를 추가합니다.
* `typer.run` 대신 `app()`을 함수처럼 실행합니다.

### 확장한 예제 실행

새 도움말을 확인합니다.

<div class="termy">

```console
$ python main.py --help

 Usage: main.py [OPTIONS] COMMAND [ARGS]...

╭─ Options ─────────────────────────────────────────╮
│ --install-completion          Install completion  │
│                               for the current     │
│                               shell.              │
│ --show-completion             Show completion for │
│                               the current shell,  │
│                               to copy it or       │
│                               customize the       │
│                               installation.       │
│ --help                        Show this message   │
│                               and exit.           │
╰───────────────────────────────────────────────────╯
╭─ Commands ────────────────────────────────────────╮
│ goodbye                                           │
│ hello                                             │
╰───────────────────────────────────────────────────╯

// When you create a package you get ✨ auto-completion ✨ for free, installed with --install-completion

// You have 2 subcommands (the 2 functions): goodbye and hello
```

</div>

`hello`의 도움말을 확인합니다.

<div class="termy">

```console
$ python main.py hello --help

 Usage: main.py hello [OPTIONS] NAME

╭─ Arguments ───────────────────────────────────────╮
│ *    name      TEXT  [default: None] [required]   │
╰───────────────────────────────────────────────────╯
╭─ Options ─────────────────────────────────────────╮
│ --help          Show this message and exit.       │
╰───────────────────────────────────────────────────╯
```

</div>

`goodbye`의 도움말을 확인합니다.

<div class="termy">

```console
$ python main.py goodbye --help

 Usage: main.py goodbye [OPTIONS] NAME

╭─ Arguments ───────────────────────────────────────╮
│ *    name      TEXT  [default: None] [required]   │
╰───────────────────────────────────────────────────╯
╭─ Options ─────────────────────────────────────────╮
│ --formal    --no-formal      [default: no-formal] │
│ --help                       Show this message    │
│                              and exit.            │
╰───────────────────────────────────────────────────╯

// Automatic --formal and --no-formal for the bool option 🎉
```

</div>

새 명령줄 프로그램을 실행해 보세요.

<div class="termy">

```console
// Use it with the hello command

$ python main.py hello Camila

Hello Camila

// And with the goodbye command

$ python main.py goodbye Camila

Bye Camila!

// And with --formal

$ python main.py goodbye --formal Camila

Goodbye Ms. Camila. Have a good day.
```

</div>

**참고** 명령이 하나이면 기본적으로 `python main.py Camila`처럼 명령 이름을 생략합니다. 여러 개이면 `python main.py hello Camila`처럼 이름을 명시해야 합니다. [단일 명령과 여러 명령](https://typer.tiangolo.com/tutorial/commands/one-or-multiple/)을 참고하세요.

### 정리

CLI 인수와 옵션의 타입을 함수 매개변수로 **한 번만** 선언합니다.

최신 Python의 표준 타입을 사용하면 됩니다.

새로운 문법이나 특정 라이브러리의 메서드와 클래스를 따로 배울 필요가 없습니다.

표준 **Python**으로 충분합니다.

`int`를 선언하는 예입니다.

```Python
total: int
```

`bool` 플래그도 마찬가지입니다.

```Python
force: bool
```

파일, 경로, 열거형(선택지)도 같은 방식으로 선언합니다. 하위 명령 그룹과 메타데이터, 추가 검증 기능도 제공합니다.

**개발자**는 편집기에서 자동 완성과 타입 검사를 사용할 수 있습니다.

**사용자**는 패키지를 설치하거나 `typer` 명령을 사용할 때 `--help`와 터미널 자동 완성(Bash, Zsh, Fish, PowerShell)을 이용할 수 있습니다.

더 많은 예제는 <a href="https://typer.tiangolo.com/tutorial/">사용자 안내서</a>를 참고하세요.

## 의존성

**Typer**의 필수 의존성은 세 가지입니다.

* <a href="https://click.palletsprojects.com/" class="external-link" target="_blank">Click</a>은 Typer의 기반인 Python CLI 개발 도구입니다.
* <a href="https://rich.readthedocs.io/en/stable/index.html" class="external-link" target="_blank"><code>rich</code></a>는 오류를 읽기 좋은 형식으로 표시합니다.
* <a href="https://github.com/sarugaku/shellingham" class="external-link" target="_blank"><code>shellingham</code></a>은 자동 완성 설치 시 현재 셸을 감지합니다.

### `typer-slim`

`typer-slim`은 과거에 `rich`, `shellingham`, `typer` 명령을 제외한 경량 버전이었습니다.

0.22.0부터 경량판 지원을 중단해 `typer-slim`도 Typer 전체를 설치합니다.

Rich를 전역에서 끄려면 환경 변수 `TYPER_USE_RICH`를 `False` 또는 `0`으로 설정하세요.

---

## filefunc 리팩터링 보고서

이 포크는 LLM을 위한 “한 파일에 한 개념” 원칙을 강제하는 [filefunc](https://github.com/park-jun-woo/filefunc)에 맞춰 typer를 재구성합니다.

### 변경 사항

| 지표 | 원본 | 변경 후 |
|---|---|---|
| 소스 파일 | 16 | 197 |
| 전체 행 | 7,374 | 15,825 |
| filefunc 위반 | 69 | 0 |
| pytest 통과 | 1155 | 1155 |
| pytest 실패 | 0 | 0 |

### 적용 규칙

| 규칙 | 설명 | 조치 |
|---|---|---|
| F1 | 파일당 함수 하나 | 함수별 파일 분리(`utils.py` → 8개) |
| F2 | 파일당 클래스 하나 | 클래스별 파일 분리(`models.py` → 15개) |
| Q1 | 중첩 깊이 최대 2 | 중첩 로직을 보조 함수로 추출 |
| Q4 | 제어문 본문 PURE 최대 10행 | 긴 반복문과 조건문 본문을 별도 함수로 추출 |
| A1/A3 | `# ff:func`와 `# ff:what` 주석 | 197개 파일에 추가 |
| I1 | 순환 임포트 금지 | 함수 본문에서 지연 임포트 |
| N4 | Black 준수 | 모든 파일에 `black` 적용 |

### 검증

- **공개 API** 공개 이름 38개 동일(`dir(typer)` 차이 0건)
- **호환성** `from typer.models import ...` 등 기존 임포트 경로 11개 유지
- **코드 보존** 삭제한 함수와 클래스 0개. 긴 함수에서 내부 보조 함수 59개 추출
- **실행 결과** 실행 테스트 5건의 표준 출력 동일
- **테스트** 1,155개 통과, 8개 건너뜀, 2개 예상된 실패로 원본과 동일

### 성능 측정

같은 컴퓨터와 Python 3.12 환경에서 측정 가능한 성능 저하는 없었습니다.

| 측정 항목 | 원본 | 변경 후 | 차이 |
|---|---|---|---|
| `from typer import Typer` | 33.9ms | 34.6ms | +2%(오차 범위 내) |
| 앱과 명령 2개 생성 | 0.0ms | 0.0ms | 0% |
| `--help` 표시 | 3.5ms | 3.5ms | 0% |
| 명령 호출 | 0.3ms | 0.3ms | 0% |

로드할 파일이 16개에서 197개로 늘며 추가된 0.7ms는 측정 오차 범위에 있습니다.

### 구조

하위 호환을 위해 `main.py`, `models.py`, `utils.py` 등 기존 파일에서 다시 내보냅니다. 분리된 파일은 `function_name.py`(snake_case) 형식을 따릅니다.

`get_command → get_group → typer_app → get_command` 같은 순환 임포트는 해당 임포트를 함수 본문으로 옮겨 지연 실행하도록 해결했습니다.

## 라이선스

이 프로젝트에는 MIT 라이선스가 적용됩니다.

## License scope

Only new copyrightable contributions by park-jun-woo to this fork, to the extent separable from upstream work, are covered by [MITNC-1.1](LICENSE-MITNC). The upstream project retains its [MIT license](LICENSE). Earlier grants remain in effect.
