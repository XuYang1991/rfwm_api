# RFWM API

基于 FastAPI 的 Python API 项目，用于对外暴露市场行情数据接口。

## 项目特性

- FastAPI 框架 - 现代、高性能的异步 Web 框架
- 自动生成 OpenAPI (Swagger) 文档
- Docker 支持 - 容器化部署
- CORS 跨域支持
- 市场行情数据代理接口

## 项目结构

```
rfwm_api/
├── app/
│   ├── api/              # API路由
│   │   ├── health.py     # 健康检查
│   │   ├── items.py      # 示例CRUD接口
│   │   └── market.py     # 市场行情接口
│   ├── core/             # 核心配置
│   │   └── config.py     # 应用配置
│   ├── models/           # 数据模型
│   ├── schemas/          # Pydantic模型
│   │   ├── item.py       # Item数据模型
│   │   └── market.py     # 市场数据模型
│   ├── services/         # 业务逻辑
│   │   └── market_service.py  # 市场服务
│   └── main.py           # 应用入口
├── tests/                # 测试文件
├── .env.example          # 环境变量示例
├── .gitignore
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

## 快速开始

### 方式一：本地运行

#### 1. 克隆项目

```bash
git clone <repository-url>
cd rfwm_api
```

#### 2. 创建虚拟环境

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. 安装依赖

```bash
pip install -r requirements.txt
```

#### 4. 配置环境变量

```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑 .env 文件，根据需要修改配置
```

#### 5. 运行应用

```bash
# 开发模式（支持热重载）
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# 或者直接运行
python -m app.main
```

### 方式二：Docker 部署

#### 1. 使用 Docker Compose

```bash
# 构建并启动容器
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止容器
docker-compose down
```

#### 2. 使用 Docker

```bash
# 构建镜像
docker build -t rfwm-api .

# 运行容器
docker run -d -p 8000:8000 --name rfwm-api rfwm-api
```

## API 文档

启动应用后，访问以下地址查看API文档：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API 端点

### 健康检查

- `GET /api/health` - 健康检查
- `GET /api/version` - 获取版本信息

### 市场行情

- `POST /api/market/kline` - 获取市场K线数据（推荐）
- `GET /api/market/kline` - 获取市场K线数据（GET方式）

#### POST 请求示例

```bash
curl -X POST "http://localhost:8000/api/market/kline" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "1#钨条",
    "type": 1,
    "spell": "wutiao"
  }'
```

#### GET 请求示例

```bash
curl "http://localhost:8000/api/market/kline?name=1%23钨条&type=1&spell=wutiao"
```

#### Python 调用示例

```python
import requests

# POST 方式
url = "http://localhost:8000/api/market/kline"
payload = {
    "name": "1#钨条",
    "type": 1,
    "spell": "wutiao"
}
response = requests.post(url, json=payload)
print(response.json())

# GET 方式
url = "http://localhost:8000/api/market/kline"
params = {
    "name": "1#钨条",
    "type": 1,
    "spell": "wutiao"
}
response = requests.get(url, params=params)
print(response.json())
```

### 示例 Items API（CRUD）

- `GET /api/items` - 获取所有items
- `GET /api/items/{item_id}` - 获取指定item
- `POST /api/items` - 创建item
- `PUT /api/items/{item_id}` - 更新item
- `DELETE /api/items/{item_id}` - 删除item

## 配置说明

环境变量配置（`.env` 文件）：

```env
# 应用配置
PROJECT_NAME=RFWM API
VERSION=1.0.0
ENVIRONMENT=development
DEBUG=True

# 服务器配置
HOST=0.0.0.0
PORT=8000

# CORS配置
# ALLOWED_ORIGINS=http://localhost:3000,http://localhost:8080
```

## 开发指南

### 添加新的 API 端点

1. 在 `app/schemas/` 中定义数据模型
2. 在 `app/services/` 中实现业务逻辑（如需要）
3. 在 `app/api/` 中创建路由文件
4. 在 `app/main.py` 中注册路由

### 代码结构说明

- `app/api/` - API 路由层，处理 HTTP 请求
- `app/schemas/` - Pydantic 模型，用于数据验证和序列化
- `app/services/` - 业务逻辑层，处理复杂的业务逻辑
- `app/core/` - 核心配置和工具函数
- `app/models/` - 数据库模型（如使用数据库）

## 技术栈

- **Python 3.11+**
- **FastAPI 0.115.5** - Web 框架
- **Uvicorn 0.32.1** - ASGI 服务器
- **Pydantic 2.10.2** - 数据验证
- **httpx 0.28.0** - HTTP 客户端
- **Docker** - 容器化

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue。
