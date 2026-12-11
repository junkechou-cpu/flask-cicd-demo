# flask-cicd-demo

虚拟化与云计算 作业11：用 AI 辅助为容器化应用搭建 GitHub Actions CI/CD 流水线。

## 应用说明

一个极简 Flask 服务，提供以下接口：

| 接口 | 说明 | 示例 |
| --- | --- | --- |
| `GET /` | 服务信息与版本 | `{"service": "flask-cicd-demo", "version": "1.0.0", "status": "ok"}` |
| `GET /health` | 健康检查 | `{"status": "healthy"}` |
| `GET /add?a=2&b=3` | 两数相加 | `{"result": 5}` |
| `GET /divide?a=10&b=4` | 两数相除 | `{"result": 2.5}` |

## 本地运行

```bash
pip install -r requirements.txt
pytest -v              # 运行单元测试
python app.py          # 启动服务，监听 0.0.0.0:5000
```

## Docker

```bash
docker build -t flask-cicd-demo .
docker run -d -p 5000:5000 flask-cicd-demo
```

## CI/CD 流水线

`.github/workflows/ci-cd.yml` 定义了三段式流水线，push 到 `main` 后自动触发：

1. **test** — checkout → setup-python → pip 安装依赖 → pytest 单元测试
2. **build-and-push** — docker buildx 构建镜像，登录 GHCR 后推送
3. **deploy** — 在 self-hosted runner 上拉取新镜像，重启容器并做健康检查

### 需要的 Repository Secrets

| Secret | 说明 |
| --- | --- |
| `GHCR_USERNAME` | GitHub 用户名（junkechou-cpu） |
| `GHCR_TOKEN` | 具有 `write:packages` 权限的 Personal Access Token |

（本作业无 DockerHub 账号，使用 GitHub Container Registry 等价替代，登录方式与 DockerHub 完全相同。）
