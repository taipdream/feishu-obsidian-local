# Feishu Bot Setup

## Recommended mode

Use Feishu long connection.

Why:

- no public callback URL
- no Cloudflare dependency
- better fit for local-first usage

## Required Feishu setup

- create a Feishu app
- enable bot capability
- subscribe to `im.message.receive_v1`
- switch event subscription mode to `使用长连接接收事件`

## Local backend setup

1. copy `backend/.env.example` to `backend/.env`
2. fill in your own credentials
3. run `backend/run_ws_client.sh`
