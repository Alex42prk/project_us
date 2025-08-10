# local_agent

## Build wheel (Poetry)
poetry install       # установит dev env, если нужно
poetry build         # создаст dist/*.whl

## Install wheel
pip install dist/local_agent-0.1.0-py3-none-any.whl

## Usage (after install)
local-agent start config.yaml      # запускает agent_core
local-agent tunnel 127.0.0.1 9000 8080 secret123   # локальный туннель
